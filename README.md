# The Vansh 2.0 Experience (Streamlit)

## Run it on your computer
    pip install -r requirements.txt
    streamlit run streamlit_app.py
It opens at http://localhost:8501.

## Put it online (Streamlit Community Cloud, free)
1. Create a **private** repository on GitHub. The project holds personal
   messages, photos and a voice note, so don't make it public.
2. Upload everything in this folder, keeping the folder structure. Include the
   hidden `.streamlit` folder and `.gitignore` (on a Mac, press Cmd+Shift+. in
   Finder to show them).
3. Go to https://share.streamlit.io, sign in with GitHub, allow access to
   private repositories, and choose **Create app**.
4. Pick the repository and branch, set the main file to `streamlit_app.py`, then
   **Deploy**. You can choose a custom address on the same screen.

## Let him open it (do not skip)
An app deployed from a private repository starts out private, so he can't open
it yet. In **Settings > Sharing**, pick one:

- **Only specific people** (most private): invite his email address. He has to
  sign in with that email to view it. Free accounts get one private app.
- **Public**: anyone with the link can open it, and search engines index public
  Streamlit apps. Set a passcode first (below).

## Passcode (recommended for a public app)
In the app's **Settings > Secrets**, add:

    passcode = "something only he would know"

Then send him the link and the passcode. Without this line there is no passcode
screen.

## Changing the content
Edit the "EDIT ME" block in `site/index.html`. Put new photos in `site/img/` and
refer to them as `./img/name.jpg` (audio: `./audio/name.mp3`). File names are
case sensitive once deployed.

## Good to know
- Free apps go to sleep after a period with no visitors. Open the link shortly
  before you send it, so he doesn't land on the wake-up screen.
- Progress and high scores are saved in the visitor's own browser.
