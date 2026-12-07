# Calibre Plugin VSCode Environment

VS Code environment for Calibre Plugin Development.

1. First, [set up your Calibre development environment](https://manual.calibre-ebook.com/develop.html) and ensure you have set the CALIBRE_DEVELOP_FROM environment variable. 

2. Simply download and copy the .vscode folder and .env file into your plugin root folder 
3. Launch VSCode and add your Plugin folder as a project, then click F5 or "Run>Start Debugging"
4. Stop debugging and restart VSCode.
5. Enjoy

The debugger script will automatically be launched when clicking F5 or "Start Debugging".
This will close any previous Calibre windows and relaunch in debug mode allowing you to step 
through the code using debugpy.

This will also install your plugin paths and Calibre Development paths into VSCode so Pylance and 
IntelliSense will work, allowing you to see broken definitions and follow definitions in separate 
imported files inside your plugin.
