# Max Adblocker 🛡️
A High-Performance Chrome Extension built with Manifest V3.

Max Adblocker is a lightweight, privacy-focused tool designed to intercept intrusive network requests and clean up webpage layouts. Built using the latest Chrome Extension Manifest V3 standards, it leverages the declarativeNetRequest API for lightning-fast ad blocking that doesn't slow down your browser.

🚀 Features
Network-Level Blocking: Intercepts ad-server requests before they even download using rules.json.

Cosmetic Filtering: Uses Content Scripts and MutationObservers to remove "ghost" ad spaces and dynamic popups.

Site-Specific Logic: Custom scripts tailored to block ads on high-traffic platforms.

Privacy-First: Operates without tracking user data, keeping your browsing history private.

Developer Friendly: Includes a background Service Worker for real-time rule-matching feedback.

🛠️ Tech Stack
JavaScript (ES6+)

JSON (Manifest V3 Architecture)

HTML/CSS (Extension UI)

Chrome API: declarativeNetRequest, Service Workers, Content Scripts.

📦 Installation (Developer Mode)
Clone this repository to your local machine.

Open Google Chrome and navigate to chrome://extensions/.

Enable Developer mode (toggle in the top right).

Click Load unpacked and select the folder containing this project.

Pin Max Adblocker to your toolbar and start browsing ad-free!

🧪 How It Works
The extension uses a two-tier defense system:

The Guard: rules.json defines a set of conditions that tell the browser which domains (like DoubleClick) to block instantly.

The Cleaner: content.js injects logic into the DOM to identify and hide elements with specific ad-related CSS classes or IDs.

📱 Suggested LinkedIn Post Caption
Since you’re posting this, here’s a caption you can use to get engagement:

Headline: I just built my own AdBlocker from scratch! 🛡️

Over the last few days, I've been diving deep into Chrome Extension Development (Manifest V3). I wanted to understand how ad-blocking actually works under the hood, so I built Max Adblocker.

What I learned: ✅ Navigating the shift from Background Pages to Service Workers. ✅ Using the declarativeNetRequest API for high-performance network filtering. ✅ Managing Cosmetic Filtering with MutationObservers to keep web layouts clean. ✅ Handling JSON validation and extension permissions.

It's one thing to use a tool, but another thing entirely to build it! Check out the repo below to see the code
