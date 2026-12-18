(function (window) {
    "use strict";

    const ACCESS_KEY = "compscitrack_access_token";
    const REFRESH_KEY = "compscitrack_refresh_token";

    function getTokens() {
        return {
            access: window.sessionStorage.getItem(ACCESS_KEY),
            refresh: window.sessionStorage.getItem(REFRESH_KEY),
        };
    }

    function getAccessToken() {
        return window.sessionStorage.getItem(ACCESS_KEY);
    }

    function setTokens(tokens) {
        if (!tokens) {
            return;
        }
        if (tokens.access) {
            window.sessionStorage.setItem(ACCESS_KEY, tokens.access);
        }
        if (tokens.refresh) {
            window.sessionStorage.setItem(REFRESH_KEY, tokens.refresh);
        }
    }

    function clearTokens() {
        window.sessionStorage.removeItem(ACCESS_KEY);
        window.sessionStorage.removeItem(REFRESH_KEY);
    }

    function getSafeReturnUrl(fallback) {
        const defaultUrl = fallback || "/";
        const params = new URLSearchParams(window.location.search);
        const candidate = (params.get("next") || params.get("return_url") || "").trim();
        if (candidate.startsWith("/") && !candidate.startsWith("//") && !candidate.startsWith("/\\")) {
            return candidate;
        }
        return defaultUrl;
    }

    function redirectToLogin(loginUrl, returnUrl) {
        const target = loginUrl || "/accounts/login/";
        const nextUrl = returnUrl || window.location.pathname + window.location.search;
        window.location.assign(target + "?next=" + encodeURIComponent(nextUrl));
    }

    function promptLogin(dialogId) {
        const el = document.getElementById(dialogId || "authPromptDialog");
        if (el && window.bootstrap && window.bootstrap.Modal) {
            window.bootstrap.Modal.getOrCreateInstance(el).show();
            return true;
        }
        return false;
    }

    window.CompSciAuth = {
        getTokens: getTokens,
        getAccessToken: getAccessToken,
        setTokens: setTokens,
        clearTokens: clearTokens,
        getSafeReturnUrl: getSafeReturnUrl,
        redirectToLogin: redirectToLogin,
        promptLogin: promptLogin,
    };
}(window));
