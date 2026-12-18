(function (window) {
    "use strict";

    function getCookie(name) {
        const prefix = name + "=";
        const parts = document.cookie ? document.cookie.split(";") : [];
        for (let i = 0; i < parts.length; i += 1) {
            const cookie = parts[i].trim();
            if (cookie.startsWith(prefix)) {
                return decodeURIComponent(cookie.slice(prefix.length));
            }
        }
        return null;
    }

    async function request(url, options) {
        const opts = Object.assign({ method: "GET", headers: {} }, options || {});
        const headers = Object.assign({}, opts.headers);

        if (opts.body && !(opts.body instanceof FormData) && !headers["Content-Type"]) {
            headers["Content-Type"] = "application/json";
            if (typeof opts.body !== "string") {
                opts.body = JSON.stringify(opts.body);
            }
        }

        const accessToken = window.CompSciAuth ? window.CompSciAuth.getAccessToken() : null;
        if (accessToken && !headers.Authorization) {
            headers.Authorization = "Bearer " + accessToken;
        }

        const method = (opts.method || "GET").toUpperCase();
        if (method !== "GET" && method !== "HEAD" && !headers["X-CSRFToken"]) {
            const csrf = getCookie("csrftoken");
            if (csrf) {
                headers["X-CSRFToken"] = csrf;
            }
        }

        opts.headers = headers;

        try {
            const response = await fetch(url, opts);
            let payload = null;
            const contentType = response.headers.get("content-type") || "";
            if (contentType.includes("application/json")) {
                payload = await response.json();
            }

            return {
                ok: response.ok,
                status: response.status,
                data: payload && payload.data !== undefined ? payload.data : payload,
                message: (payload && payload.message) || (response.ok ? "OK" : "Request failed."),
                errors: (payload && payload.errors) || {},
            };
        } catch (err) {
            return {
                ok: false,
                status: 0,
                data: null,
                message: err && err.message ? err.message : "Network error.",
                errors: {},
            };
        }
    }

    window.CompSciAPI = {
        request: request,
        get: function (url, options) {
            return request(url, Object.assign({}, options, { method: "GET" }));
        },
        post: function (url, body, options) {
            return request(url, Object.assign({}, options, { method: "POST", body: body }));
        },
    };
}(window));
