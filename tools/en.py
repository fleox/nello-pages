EMAIL = '<a href="mailto:frederic.leaux@gmail.com">frederic.leaux@gmail.com</a>'
EULA = "https://www.apple.com/legal/internet-services/itunes/dev/stdeula/"

L = {
    "dir": "en", "hreflang": "en", "short": "EN", "name": "English",
    "skip": "Skip to content",
    "langs_label": "Language", "pages_label": "Pages",
    "updated": "Last updated: 19 December 2026",
    "footer": "Nello is published by Frederic Leaux. This website uses no cookies and no analytics.",
    "nav": {"privacy": "Privacy", "terms": "Terms of use", "support": "Support", "legal": "Legal notice"},
    "hub_title": "Legal and support",
    "hub_desc": "Privacy policy, terms of use, support and legal notice of the Nello brain-training app.",
    "hub_lead": "Nello is a brain-training game app for iPhone and iPad. Here you will find how it handles your information, the rules for using it, and help.",
    "blurb": {
        "privacy": "No account, no data collected: everything stays on your device.",
        "terms": "The rules for using Nello and Nello Unlimited.",
        "support": "Answers to common questions and how to contact us.",
        "legal": "Who publishes Nello and who hosts this website.",
    },
    "pages": {
        "privacy": {
            "title": "Privacy policy",
            "desc": "How the Nello app handles your information: no account, no data collected, everything stays on your device.",
            "intro": "This policy explains how the Nello app (the “app”) handles your information. Nello is published by Frederic Leaux (“we”, “us”).",
            "sections": [
                ("!In short", """
<ul>
<li>Nello has no account and asks for no name, email address or phone number.</li>
<li>We collect no data. The app makes no network connection: no analytics, no advertising, no tracking, no third-party code.</li>
<li>Your profile, results and settings are stored only on your device. You can erase them at any time.</li>
<li>Purchases are processed by Apple. We never see your payment details.</li>
</ul>"""),
                ("1. Data we do not collect", """
<p>We do not collect, store on our servers, share or sell any personal data. The app contains no analytics tool, no advertising, no tracking technology and no third-party code, and it does not connect to the internet to send or receive data about you.</p>
<p>In particular, the app does not access your location, contacts, photos, camera, microphone or health data, and does not use any advertising identifier.</p>
<p>On the App Store, Nello’s privacy label is “Data Not Collected”.</p>"""),
                ("2. Data stored on your device", """
<p>To work, the app keeps the following information <strong>only on your device</strong>, in a single file inside the app’s private storage:</p>
<ul>
<li>your profile, if you fill it in: the goals you choose and an age band (both optional);</li>
<li>your game results: levels, sessions, scores and benchmarks;</li>
<li>your settings (sounds, vibrations, reminders);</li>
<li>the progress of Nello, the app’s mascot.</li>
</ul>
<p>We have no access to this file. It is deleted when you delete the app. You can also erase it at any time in the app: <strong>Settings › Erase All My Data</strong>.</p>
<p>If you back up your device to iCloud or to a computer, this file is included in that backup like the data of any other app. Backups are handled by Apple or by you, under your own settings; we have no access to them.</p>"""),
                ("3. Notifications", """
<p>Reminders (daily training, benchmark due) and the badge on the app icon are optional. They are <strong>local notifications</strong>: they are scheduled by the app on your device, and nothing is sent to us or to any server. The app asks for your permission before showing any. You can turn them off at any time in the app’s settings or in your device’s settings.</p>"""),
                ("4. Spoken words", """
<p>One game (Cocktail Party) plays words spoken by the voices built into iOS. The speech is generated on your device. The app does not use the microphone and does not listen to or record you.</p>"""),
                ("5. Purchases", """
<p>Nello offers one optional in-app purchase, Nello Unlimited. Payment is processed entirely by Apple through the App Store. We do not receive your name, your Apple Account details or your payment information: the app only receives from Apple the confirmation that the purchase was made, so that it can unlock it. Apple handles this information under its own <a href="https://www.apple.com/legal/privacy/">privacy policy</a>.</p>"""),
                ("6. Information provided by Apple", """
<p>As for any app on the App Store, Apple may provide us with aggregated statistics (for example the number of downloads and purchases) and, only if you have agreed to share analytics with app developers in your device’s settings, anonymous crash reports. This information does not identify you and is governed by Apple’s privacy policy.</p>"""),
                ("7. Children", """
<p>Nello is intended for a general audience. Since the app collects no data from anyone, it collects no data from children. Parents can manage purchases with Apple’s parental controls (Ask to Buy, Screen Time).</p>"""),
                ("8. Your rights", """
<p>Under data protection law (including the EU General Data Protection Regulation), you have rights of access, rectification, erasure, restriction, portability and objection. Because we hold no personal data about you, there is nothing for us to access, correct or delete: the data used by the app is on your device and under your control. If you have a question, you can contact us at any time. You also have the right to lodge a complaint with a data protection authority (in France, the CNIL).</p>"""),
                ("9. This website", """
<p>This website uses no cookies, no analytics and no tracking. It is hosted by GitHub Pages; GitHub may process technical data such as IP addresses for security and operation, under the <a href="https://docs.github.com/en/site-policy/privacy-policies/github-general-privacy-statement">GitHub General Privacy Statement</a>.</p>"""),
                ("10. Changes to this policy", """
<p>If we change this policy, we will publish the new version on this page and update the date above. If the app ever began to collect data, we would update this policy and the App Store privacy label before that change takes effect.</p>"""),
                ("11. Contact", f"""
<p>Frederic Leaux<br>Email: {EMAIL}</p>"""),
            ],
        },
        "terms": {
            "title": "Terms of use",
            "desc": "Terms of use of the Nello app: licence, Nello Unlimited purchase, no medical advice, liability, governing law.",
            "intro": "These terms govern your use of the Nello app (the “app”), published by Frederic Leaux (“we”, “us”). By downloading or using the app, you accept them.",
            "sections": [
                ("1. Licence", f"""
<p>We grant you a personal, non-exclusive, non-transferable licence to use the app for non-commercial purposes on Apple devices that you own or control, as permitted by the App Store Terms and Conditions.</p>
<p>For apps downloaded from the App Store, Apple’s <a href="{EULA}">Licensed Application End User License Agreement</a> (standard EULA) applies. These terms complement it; if they conflict, the standard EULA prevails.</p>"""),
                ("2. Free version and Nello Unlimited", """
<p>The app can be downloaded for free. The free version gives access to every game, with today’s programme, up to 10 minutes of play a day and 2 benchmarks.</p>
<p><strong>Nello Unlimited</strong> is an optional in-app purchase that removes these limits. It is a <strong>one-time payment, not a subscription</strong>: there is no renewal and no recurring charge. The price, including applicable taxes, is shown in the App Store before you confirm.</p>
<ul>
<li>Payment, invoicing and refunds are handled by Apple under its own terms. You can request a refund from Apple at <a href="https://reportaproblem.apple.com/">reportaproblem.apple.com</a>.</li>
<li>Your purchase is linked to your Apple Account. To use it on another device or after reinstalling the app, use <strong>Settings › Restore Purchase</strong>.</li>
<li>Erasing your data in the app does not cancel your purchase.</li>
</ul>"""),
                ("3. Changes to the app", """
<p>We may update the app to fix problems, improve it, or add, change or remove games and features. We will keep the features you paid for with Nello Unlimited available for the lifetime of the app, in their current or an equivalent form.</p>"""),
                ("4. No medical advice", """
<p>Nello is a set of games. It trains and measures your performance in its own tasks; its scores, levels and benchmarks describe that performance only.</p>
<p>The app is <strong>not a medical device</strong>. It does not diagnose, treat or prevent any disease or condition, and it gives no medical advice. If you have concerns about your memory, attention or any other aspect of your health, please consult a health professional.</p>"""),
                ("5. Acceptable use", """
<p>You agree not to copy, resell or redistribute the app, and not to decompile or reverse engineer it, except where the law expressly allows it. Please play in a safe place, and never while driving or doing anything that requires your full attention.</p>"""),
                ("6. Intellectual property", """
<p>The app and its content (games, texts, graphics, sounds, the Nello mascot and the Nello name) are protected by intellectual property law and belong to Frederic Leaux or their licensors. Third-party components, such as the Manrope font (SIL Open Font License), are listed in the app under Settings › Credits and Licences.</p>"""),
                ("7. Liability", """
<p>We take care to make the app work well, but we cannot guarantee that it will be free of errors or always available on every device.</p>
<p>To the extent permitted by law, we are not liable for indirect damages, or for the loss of data stored on your device (for example when the app is deleted or the device is reset). Your data is stored on your device only, so we cannot recover it.</p>
<p>Nothing in these terms limits or excludes liability that cannot be limited or excluded by law, in particular for gross negligence or wilful misconduct, nor your statutory rights as a consumer, including the legal guarantee of conformity for digital content.</p>"""),
                ("8. Changes to these terms", """
<p>We may update these terms, for example when the app changes. The new version will be published on this page with its date. Significant changes will apply only after they are published.</p>"""),
                ("9. Governing law", """
<p>These terms are governed by French law. If you are a consumer, you also keep the protection of the mandatory provisions of the law of your country of residence. In case of a dispute, please contact us first so that we can try to find an amicable solution; failing that, the dispute will be brought before the competent courts under the applicable rules.</p>"""),
                ("10. Contact", f"""
<p>Frederic Leaux<br>Email: {EMAIL}</p>"""),
            ],
        },
        "support": {
            "title": "Support",
            "desc": "Help for the Nello app: restore a purchase, erase your data, notifications, Family Sharing, language, contact.",
            "intro": "Answers to the most common questions about Nello. If yours is not here, write to us.",
            "sections": [
                ("Purchase", """
<details><summary>How do I restore my purchase?</summary>
<p>Open <strong>Settings</strong> in the app and tap <strong>Restore Purchase</strong>. Make sure you are signed in with the same Apple Account you used to buy Nello Unlimited. Restoring is free.</p></details>
<details><summary>What is the difference between the free version and Nello Unlimited?</summary>
<p>The free version gives access to every game, with today’s programme, 10 minutes of play a day and 2 benchmarks. Nello Unlimited removes these limits with a one-time payment. It is not a subscription: there is nothing to cancel.</p></details>
<details><summary>Can my family use my purchase?</summary>
<p>Yes. Nello Unlimited supports Family Sharing: if you have set up Family Sharing with purchase sharing turned on, members of your family group can use it on their own devices. They may need to tap <strong>Restore Purchase</strong> in Settings.</p></details>
<details><summary>How do I get a refund?</summary>
<p>Purchases are handled by Apple. You can request a refund at <a href="https://reportaproblem.apple.com/">reportaproblem.apple.com</a>.</p></details>"""),
                ("Your data", """
<details><summary>How do I erase my data?</summary>
<p>In the app, open <strong>Settings</strong> and tap <strong>Erase All My Data</strong>. Your levels, sessions and benchmarks are deleted from the device; your purchase is kept. Deleting the app also deletes all its data.</p></details>
<details><summary>Will I keep my results on a new iPhone?</summary>
<p>Your results are stored only on your device, never on our servers. They come with you if you set up your new device from a backup of the old one (iCloud or computer).</p></details>
<details><summary>Does Nello send my data anywhere?</summary>
<p>No. The app makes no network connection and collects no data. See our <a href="../privacy/">privacy policy</a>.</p></details>"""),
                ("Notifications", """
<details><summary>How do I turn reminders on or off?</summary>
<p>In the app, open <strong>Settings</strong> and use the switches in <strong>Reminders</strong>: daily training, benchmark due, and the badge on the app icon. Reminders are created on your device; nothing is sent anywhere.</p></details>
<details><summary>I don’t receive any reminders.</summary>
<p>Notifications may be turned off for Nello in your device’s settings. In the app, tap <strong>Allow Notifications in Settings</strong>, or go to the iPhone Settings › Notifications › Nello. Note that you get no reminder on a day you have already trained.</p></details>"""),
                ("Language and sound", """
<details><summary>How do I change the language?</summary>
<p>Nello follows your device’s language: English, French, German, Spanish, Italian or Brazilian Portuguese. To use a different language for Nello only, open the iPhone Settings › Apps › Nello › Language.</p></details>
<details><summary>I can’t hear the voices in Cocktail Party.</summary>
<p>Check your device’s volume. The game uses the voices built into iOS for your language; you can download more voices in the iPhone Settings › Accessibility › Spoken Content › Voices.</p></details>
<details><summary>Is Nello a medical test?</summary>
<p>No. Nello trains and measures your performance in its own games. It is not a medical device and gives no diagnosis or medical advice.</p></details>"""),
                ("Contact", f"""
<p>Write to us at {EMAIL}. To help us answer quickly, please tell us your device model, its iOS version and the app version (shown in the app’s Settings), and describe what happened.</p>"""),
            ],
        },
        "legal": {
            "title": "Legal notice",
            "desc": "Legal notice of the Nello app and website: publisher, contact and hosting.",
            "intro": "",
            "sections": [
                ("Publisher", f"""
<p>The Nello app and this website are published by:</p>
<p>Frederic Leaux<br>Email: {EMAIL}</p>
<p>Publication director: Frederic Leaux</p>"""),
                ("Hosting", """
<p>This website is hosted by GitHub, Inc. (GitHub Pages)<br>88 Colin P. Kelly Jr. Street<br>San Francisco, CA 94107<br>USA<br><a href="https://github.com/">github.com</a></p>
<p>The Nello app is distributed through Apple’s App Store.</p>"""),
                ("Intellectual property", """
<p>The Nello name, the mascot, the app and the content of this website are protected by intellectual property law. Any reproduction without permission is prohibited. The Manrope font is used under the SIL Open Font License.</p>"""),
                ("Personal data", """
<p>Neither the app nor this website collects personal data, and this website uses no cookies. See the <a href="../privacy/">privacy policy</a>.</p>"""),
            ],
        },
    },
}
