app_name = "agriventure"
app_title = "Agriventure"
app_publisher = "Dux"
app_description = "Custom ERPNext purchasing portal"
app_email = "dev@duxdigitech.in"
app_license = "mit"

# The whole app is one Desk page. It ships no DocType, so nothing already on the site is
# overwritten by a migrate, and it registers no doc_event, so no existing document behaves
# any differently for having installed this.
page_js = {"agriventure-portal": "public/js/agriventure.js"}

# The app is a WebView on this same site, so after a logout it lands on /login and
# the branded screen it opened with is gone. These dress that page to match - the JS
# only marks the page when the shell's user agent says we are in the app, and the CSS
# does the rest. A browser matches neither and sees the standard login.
web_include_js = "/assets/agriventure/js/agriventure-login.js"
web_include_css = "/assets/agriventure/css/agriventure-login.css"

# The page injects its own stylesheet (see ensureStyles), so app_include_css would only put
# these rules on every other Desk page for nothing.

after_install = "agriventure.install.after_install"
