# Calibre Plugin VSCode Environment

VS Code environment for Calibre Plugin Development.

1. First set up your CALIBRE_DEVELOP_FROM environment variable. 
2. Simply download and copy the .vscode folder and .env file into your plugin root folder 
3. Launch VSCode & Click F5 or "Run>Start Debugging"
4. Stop debugging and restart VS Code.
5. Enjoy

The debugger script will automatically be launched when clicking F5 or "Start Debugging".
This will close any previous Calibre windows and relaunch in debug mode allowing you to step 
through the code using debugpy.

This will also install your plugin paths and Calibre Development paths into VSCode so pylance and 
intellisense will work, allowing you to see broken definitions and follow definitions in seperate 
imported files inside your plugin.
