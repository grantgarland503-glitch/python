# Training Time Tracker

Tap **Start** when you begin training, tap **Done** when you finish. The app
adds up your total time and shows it as **days, hours, minutes, and seconds**
(tap any of those cards to see the big number), plus a **daily history** of how
long you trained each day (Wednesday: 3h, Friday: 1h, …).

There are two versions in this repo:

## 📱 Phone app (recommended) — `docs/`

A self-contained web app with **no server required**. It saves your data right
on your phone (in the browser), so it keeps working even when the app is closed
and your phone is off — when you reopen it, it figures out the elapsed time from
the moment you hit Start.

### Put it on your phone (one-time setup)

1. **Turn on GitHub Pages** (you only do this once):
   - Go to this repo on GitHub → **Settings** → **Pages**
   - Under *Build and deployment → Source*, choose **GitHub Actions**
2. The included workflow (`.github/workflows/deploy-pages.yml`) publishes the
   app automatically. After it finishes, your live link will be:

   ```
   https://grantgarland503-glitch.github.io/python/
   ```

3. **Open that link on your phone**, then add it to your home screen:
   - **iPhone (Safari):** Share button → *Add to Home Screen*
   - **Android (Chrome):** ⋮ menu → *Install app* / *Add to Home Screen*

Now you have a tappable app icon. Open it, hit **Start**, train, hit **Done**.
Everything is saved on your device.

> Note: data is stored per-device. If you clear your browser data or switch
> phones, the history won't carry over.

## 💻 Local desktop version — `app.py` (optional)

A Flask version that stores data in `training_data.json` on your computer.

```bash
pip install -r requirements.txt
python app.py
# open http://localhost:5000
```

This one only runs while your computer and the server are on, so it can't be
used from your phone — the `docs/` version above is the one for that.
