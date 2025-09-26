
# Albert Launcher Plugin for Positron

This is a plugin for the [Albert launcher](https://albertlauncher.github.io/) which you can use to open projects/folders inside the Data Science IDE [Positron](https://positron.posit.co/).


![Screen shot of using the launcher](demo.png)


## Requirements

- Albert launcher installed & Python Plugins enabled (which assumes you have Python on your computer as well)
- Positron installed
- [Project Manager Extension](https://marketplace.visualstudio.com/items?itemName=alefragnani.project-manager) installed inside of Positron
- Created or linked to projects inside the project manager

## Installation & Usage

1. Clone this repo into your user directory for Albert Python plugins. See documented plugin directories inside the [Albert documentation](https://albertlauncher.github.io/gettingstarted/extension/python/#plugin-directories). 
You can also find this inside your Albert settings: 

    ![Screen shot of Albert settings highlighting button to find user directory](settings.png)

    If you're on Ubuntu your user directory will most likely be `~/.local/share/albert/python/plugins`. In that case, you can run

    ```{.sh}
    git clone https://github.com/AlbertRapp/albert-launcher-positron-extension ~/.local/share/albert/python/plugins/albert-launcher-positron-extension
    ```

    If you're on Mac, your user directory will most likely be `~/Library/Application Support/Albert/python/plugins`. In that case, you can run

    ```{.sh}
    git clone https://github.com/AlbertRapp/albert-launcher-positron-extension ~/Library/Application\ Support/Albert/python/plugins/albert-launcher-positron-extension
    ```

2. Restart Albert and activate the extension inside Albert's settings.

3. Type `pos ` followed by your project/folder name and open selected project/folder.

