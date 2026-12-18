from django.contrib.auth import get_user_model
from django.test import RequestFactory, TestCase

from apps.shared.api import api_error, api_success
from apps.shared.auth import build_login_prompt_context, get_safe_return_url, issue_jwt_pair


class PanelAndComponentTests(TestCase):
    def test_public_site_renders_common_components_and_helpers(self):
        response = self.client.get("/")
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "navbar-expand-lg")
        self.assertContains(response, "table-responsive")
        self.assertContains(response, "authPromptDialog")
        self.assertContains(response, "js/auth.js")
        self.assertContains(response, "js/api.js")

    def test_curriculum_page_renders_empty_state(self):
        response = self.client.get("/curriculum/")
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "No curriculum modules published yet.")

    def test_user_panel_and_login_page_render(self):
        dashboard = self.client.get("/accounts/")
        self.assertEqual(dashboard.status_code, 200)
        self.assertContains(dashboard, "No enrolled courses yet.")

        login = self.client.get("/accounts/login/?next=/accounts/")
        self.assertEqual(login.status_code, 200)
        self.assertContains(login, 'name="next" value="/accounts/"')
        self.assertContains(login, 'name="username"')
        self.assertContains(login, 'name="password"')

    def test_login_page_blocks_external_return_url(self):
        login = self.client.get("/accounts/login/?next=https://evil.example.com/")
        self.assertEqual(login.status_code, 200)
        self.assertContains(login, 'name="next" value="/accounts/"')
        self.assertNotContains(login, "evil.example.com")

    def test_login_post_success_and_error_cases(self):
        get_user_model().objects.create_user(username="learner1", password="StrongPass123!")

        bad = self.client.post("/accounts/login/", {"username": "learner1", "password": "wrong"})
        self.assertEqual(bad.status_code, 401)
        self.assertContains(bad, "Invalid username or password.", status_code=401)

        ok = self.client.post(
            "/accounts/login/?next=/curriculum/",
            {"username": "learner1", "password": "StrongPass123!", "next": "/curriculum/"},
        )
        self.assertRedirects(ok, "/curriculum/", fetch_redirect_response=False)

        blocked = self.client.post(
            "/accounts/login/",
            {"username": "learner1", "password": "StrongPass123!", "next": "https://evil.example.com/"},
        )
        self.assertRedirects(blocked, "/accounts/", fetch_redirect_response=False)

    def test_web_admin_panel_renders(self):
        response = self.client.get("/web-admin/")
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "No admin items to display.")
        self.assertContains(response, "authPromptDialog")

    def test_no_setup_or_health_endpoints_exist(self):
        self.assertEqual(self.client.get("/setup/").status_code, 404)
        self.assertEqual(self.client.get("/health/").status_code, 404)


class SharedHelpersTests(TestCase):
    def setUp(self):
        self.factory = RequestFactory()

    def test_api_success_and_error_envelopes(self):
        ok_resp = api_success(data={"id": 1}, message="Created", status=201)
        self.assertEqual(ok_resp.status_code, 201)
        self.assertEqual(ok_resp.data, {"success": True, "message": "Created", "data": {"id": 1}})

        err_resp = api_error(message="Invalid input", errors={"username": ["Required"]}, status=400)
        self.assertEqual(err_resp.status_code, 400)
        self.assertEqual(
            err_resp.data,
            {"success": False, "message": "Invalid input", "errors": {"username": ["Required"]}},
        )

    def test_get_safe_return_url(self):
        valid_req = self.factory.get("/accounts/login/?next=/web-admin/", HTTP_HOST="testserver")
        self.assertEqual(get_safe_return_url(valid_req, default="/"), "/web-admin/")

        unsafe_req = self.factory.get("/accounts/login/?next=//evil.com/phish", HTTP_HOST="testserver")
        self.assertEqual(get_safe_return_url(unsafe_req, default="/accounts/"), "/accounts/")

    def test_issue_jwt_pair_and_prompt_context(self):
        user = get_user_model().objects.create_user(username="student1", password="StrongPass123!")
        tokens = issue_jwt_pair(user)
        self.assertIn("access", tokens)
        self.assertIn("refresh", tokens)
        self.assertTrue(tokens["access"])
        self.assertTrue(tokens["refresh"])

        req = self.factory.get("/accounts/", HTTP_HOST="testserver")
        prompt = build_login_prompt_context(req)
        self.assertEqual(prompt["dialog_id"], "authPromptDialog")
        self.assertEqual(prompt["confirm_url"], "/accounts/login/?next=/accounts/")
