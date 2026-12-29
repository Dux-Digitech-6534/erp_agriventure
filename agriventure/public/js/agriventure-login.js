/* Agriventure - mark the login page when it is being shown inside the app.
 *
 * The app is a WebView around this same site, so after a logout Frappe hands it
 * the ordinary /login page and the branded screen the app opened with is gone.
 * Nothing here changes how signing in works: it only sets a class, and the
 * stylesheet beside this file dresses Frappe's own form to match the app.
 *
 * The app is recognised by the user agent its shell appends (appendUserAgent:
 * "AgriventureApp" in capacitor.config.json), with Capacitor's own marker as a
 * fallback. A browser matches neither and keeps the standard page.
 */
(function () {
	try {
		var inApp = /AgriventureApp/i.test(navigator.userAgent || "")
			|| !!(window.Capacitor && (window.Capacitor.isNativePlatform
				? window.Capacitor.isNativePlatform() : true));
		if (inApp) document.documentElement.classList.add("agri-app");
	} catch (e) {
		/* a login page that cannot read its own user agent still logs people in */
	}
})();
