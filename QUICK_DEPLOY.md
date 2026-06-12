# Quick Deployment Guide - PythonAnywhere

This is the fastest way to get your To-Do app online and shareable with others. No git required!

## Step 1: Create PythonAnywhere Account

1. Go to https://www.pythonanywhere.com
2. Click "Sign up" (it's free!)
3. Fill in your details and create account
4. Check your email and verify your account

## Step 2: Create a Web App

1. After logging in, click the "Web" tab (top menu)
2. Click the big "+ Add a new web app" button
3. Click "Next"
4. Select "Flask" as the framework
5. Click "Next"
6. Select "Python 3.10" (or latest available)
7. Click "Next"
8. Leave the path as `/home/yourusername/mysite` and click "Next"

## Step 3: Upload Your Files

1. Click the "Files" tab (top menu)
2. Go into the `mysite` folder
3. Delete the existing `flask_app.py` file
4. Upload these files from your computer:
   - `app.py` (rename it to `flask_app.py` when uploading)
   - `requirements.txt`
   - `templates` folder (upload the whole folder)

**To upload files:**
- Click "Upload a file" button
- Select the file from your computer
- For the templates folder, click "New directory" named "templates", then go into it and upload `index.html`

**IMPORTANT:** Rename `app.py` to `flask_app.py` when uploading to PythonAnywhere.

## Step 4: Install Dependencies

1. Click the "Consoles" tab (top menu)
2. Click "Bash" to open a console
3. Type this command and press Enter:
   ```bash
   pip install -r requirements.txt
   ```
4. Wait for installation to complete

## Step 5: Configure the Web App

1. Go back to the "Web" tab
2. Scroll down to "WSGI configuration file"
3. Click the link to edit the WSGI file
4. Replace the entire content with this:

```python
import sys
import os

# Add your site directory to the path
sys.path.insert(0, '/home/yourusername/mysite')

# Import your Flask app
from flask_app import app as application

# For debugging (remove in production)
application.debug = True
```

**IMPORTANT:** Replace `yourusername` with your actual PythonAnywhere username.

5. Click "Save"

## Step 6: Reload Your App

1. Still in the "Web" tab
2. Click the big green "Reload" button at the top
3. Wait a few seconds

## Step 7: Access Your App

1. In the "Web" tab, look for "Configuration"
2. You'll see a URL like: `https://yourusername.pythonanywhere.com`
3. Click that link or copy and paste it in your browser
4. Your To-Do app is now live! 🎉

## Share Your App

Copy the URL (e.g., `https://yourusername.pythonanywhere.com`) and share it with anyone!

They can:
- Add tasks
- Edit tasks
- Delete tasks
- Mark tasks complete
- All changes are saved automatically

## Troubleshooting

**If you see a 500 error:**
- Go to "Web" tab and check the error logs
- Make sure you renamed `app.py` to `flask_app.py`
- Make sure the templates folder is in the right place

**If the app doesn't load:**
- Make sure you clicked "Reload" after making changes
- Check that all files are uploaded correctly
- Verify the WSGI configuration has your correct username

**If templates don't load:**
- Make sure the `templates` folder is inside `mysite`
- Make sure `index.html` is inside the `templates` folder

## Need Help?

- PythonAnywhere has great documentation: https://help.pythonanywhere.com
- Check their forums for common issues

## Your App is Now Public!

Anyone with the URL can use your To-Do List app. The data is stored in a database on PythonAnywhere's servers, so it persists even if you close your browser.

**Your shareable URL will be:**
`https://yourusername.pythonanywhere.com`

Replace `yourusername` with your actual PythonAnywhere username.
