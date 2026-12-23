---
unity_version: "6000.3"
documentation_set: "Manual"
source_html: "Manual/Console.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/Manual/Console.html"
source_sha256: 72b6dd0b926e77f2bf3499ebbf86ee598b9c6a546d9de6edb1be3eda2cc3be37
---

# Console window reference

The **Console** window displays errors, warnings, and other messages the Unity Editor generates. These errors and warnings help you find issues in your project, such as script compilation errors. They also alert you about actions the Editor takes automatically, such as replacing missing meta files, which can cause an issue somewhere else in your project.

To help you debug your project, use the [Debug](class-Debug.md) class to print your own messages to the Console. For example, you can print the value of a variable at certain points in your script to track how the value changes.

## Console window interface

To open the Console, from Unity’s main menu go to **Window** > **General** > **Console**.

![The Console window displays a series of error messages and a warning.](../../uploads/Main/Console.png)


The Console window displays a series of error messages and a warning.

**A**. The Console toolbar has options to control how to display messages, and to [search and filter](#search) messages.

**B**. The More (⋮) menu has options to [customize the Console window](#console-menu). You can open log files, control how much of each message is visible in the list, and set stack trace options.

**C**. The Console list displays an entry for each logged message. Select a message to display its entire text in the detail area. You can choose how many lines of each message to display here. For more information, refer to [Log Entry](#console-menu).

**D**. The detail area displays the full text of the selected message. If you enable stack trace, the detail area displays references to specific lines in code files as clickable links.

## Console toolbar options

The toolbar of the Console window has options to control how to display messages, and to search and filter messages.

| **Property**: | **Description**: |
| --- | --- |
| **Clear** | Removes any messages generated from your code but retains compiler errors.   Opens a dropdown menu with the following options:  - **Clear On Play**: Clears the Console automatically whenever you enter Play mode. - **Clear on Build**: Clears the Console when you build the Project. - **Clear on Recompile**: Clears the Console when you recompile the Project. |
| **Collapse** | Displays only the first instance of recurring error messages.   This is useful for runtime errors, such as null references, that are sometimes generated on each frame update. |
| **Error Pause** | Pauses playback when you call [`Debug.LogError`](../ScriptReference/Debug.LogError.md) from a script.   Use this to freeze playback at a specific point in the execution and inspect the Scene. This option doesn’t pause playback when you call [`Debug.Log`](../ScriptReference/Debug.Log.md) from a script. |
| **[Attach-to-Player]** | Opens a drop-down menu with options to connect to [development Player builds](building-introduction.md) running on your local machine or other remote devices, and displays their Player logs in the Console. This option is labeled with the name of the currently connected Player instance, or as **Editor** if the Console isn’t connected to a Player.     - **Player Logging**: If the Console is connected to a built development Player, this enables Player logging for the build. Disable this option to suspend logging and to hide the rest of the options in this drop-down menu. Select any build listed below **Player Logging** to display its log in the Console window. - **Editor**: If selected, indicates that the Console is currently displaying logs from the Unity Editor application rather than a Player build. - `<Enter IP>`: Opens the **Enter Player IP** dialog, where you can specify the IP address of a development build on a remote device. To connect to the build, select **Connect** in the dialog, and add it to the list of development builds at the bottom of the drop-down menu. - [DEVELOPMENT BUILDS]: Lists the available development builds. This includes autodetected builds, and those that you add using the **Enter IP** option. |

## Search and filter Console output

You can search Console messages for specific keywords from the Console search bar. As you type a search term, the Console filters messages to display only those that contain matching text. The Console highlights only the first match in the message text, and only if it’s in the visible part of the message.

You can search for anything that appears in any Console message, including numerals and special characters. For example, you can search for the time the Console logged a message.

The search looks for exact matches of what you type in the search bar. You can’t search for two different terms at once, or use common search engine operators.

You can also filter Console messages by type. Click the buttons beside the search bar to toggle:

| **Button** | **Function** |
| --- | --- |
| Messages switch    **Messages switch** | Displays the number of messages in the Console. Click to display or hide messages. |
| Warnings switch    **Warnings switch** | Displays the number of warnings in the Console. Click to display or hide warnings. |
| Errors switch    **Errors switch** | Displays the number of errors in the Console. Click to display or hide errors. |

## Customize Console window

To customize the Console window, open the More (⋮) menu. It contains the following options:

| **Option** | **Function** |
| --- | --- |
| **Open Player Log** | Opens the log file for the Player build. For more information about Player logs, refer to [Player-related log locations](log-files.md#player). |
| **Open Editor Log** | Opens the log file for the Editor. For more information about Editor logs, refer to [Editor-related log locations](log-files.md#log-locations). |
| **Show Timestamp** | Displays a timestamp on each Console message. |
| **Log Entry** | Adjusts the line count for each Console entry. Each Console entry can be up to 10 lines long.    **Note**: The line count doesn’t affect the Console search function. If the matching text is on a hidden line, the search returns the message in the results, but doesn’t expand it to reveal or highlight the matching text. |
| **Use Monospace font** | Displays Console messages in Monospace font. |
| **Strip logging callstack** | Hides methods marked in script as `[HideInCallstack]` from the call stack in the detail area of a selected Console message. For more information, refer to [HideInCallstackAttribute](../ScriptReference/HideInCallstackAttribute.md). |
| **Stack Trace Logging** | Controls the amount of detail in the stack trace information for Console messages and for log files. For more information, refer to [Stack trace logging](stack-trace.md). |
| **Binding Console Logs** | Defines the logging level for the [binding system](UIE-data-binding.md). For more information about logging in the binding system, refer to [Define logging levels](UIE-runtime-binding-logging-levels.md). |

## Additional resources

- [Debugging and diagnostics](debugging-and-diagnostics.md)
- [Log files reference](log-files.md)
