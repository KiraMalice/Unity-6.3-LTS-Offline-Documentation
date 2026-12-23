---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Screen.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Screen.html"
source_sha256: bbd077842a3804d3dd30ef697be28ece37a0988239397c7495bcd3fae029c087
---

# Screen

class in
UnityEngine

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

Provides access to display information.

Use this class to get a list of supported screen resolutions, change the current resolution, or hide/show the system mouse pointer.  
  
When you launch your application, Unity immediately needs to use settings like the screen's resolution and full-screen mode to render the first frame before any custom code starts to run. This means Unity doesn't initially use your code to configure these settings. Instead, Unity gets the values of these settings from command line arguments, [Player settings](../Manual/class-PlayerSettings.md), or from [PlayerPrefs](PlayerPrefs.md).  
  
**Priority of initial startup settings**  
  
Unity determines the initial startup settings based on the following order of priority (highest to lowest):

1. **Command line arguments**: If you specify a setting's value via command line, Unity prioritizes and uses that setting.
2. **Changed Player settings**: If you don't use the command line to configure the setting, and you modify the setting's value in the Player settings, Unity uses those values. For example, in the Player settings, if you change **Fullscreen Mode**, **Default Screen Width**, or **Default Screen Height**, Unity will use those values to change the screen's full-screen mode and resolution at startup.
3. **Stored PlayerPrefs**: If you don't specify a setting's value via command line or Player settings, Unity checks if the setting is stored in [PlayerPrefs](PlayerPrefs.md), and uses the setting if found.
4. **Default Player settings**: Otherwise, Unity uses the original default Player settings as a fallback.

You can also implement your own logic, but Unity will only apply your logic after it starts to execute code.  
  
**Persistence of Screen settings**  
  
During gameplay, if the user changes the Screen settings, the settings will persist between launches. Unity writes these settings to [PlayerPrefs](PlayerPrefs.md), which saves these settings and stores them differently depending on the platform. Unity saves the following settings to [PlayerPrefs](PlayerPrefs.md):

- Full-screen mode
- Resolution (width and height)
- Display and game window position

Unity saves the settings to [PlayerPrefs](PlayerPrefs.md) when any of the following situations occur:

- The application or user moves the window.
- The full-screen mode changes, either when you call [Screen.SetResolution](Screen.SetResolution.md), or the user presses **Alt** + **Enter** on Windows or **Option** + **Enter** on Mac.
- The render resolution changes, such as when you call [Screen.SetResolution](Screen.SetResolution.md), the user drags the window to resize it, or the user moves the window to a display with a different DPI.

### Static Properties

| Property | Description |
| --- | --- |
| [autorotateToLandscapeLeft](Screen-autorotateToLandscapeLeft.md) | Enables auto-rotation to landscape left. |
| [autorotateToLandscapeRight](Screen-autorotateToLandscapeRight.md) | Enables auto-rotation to landscape right. |
| [autorotateToPortrait](Screen-autorotateToPortrait.md) | Enables auto-rotation to portrait. |
| [autorotateToPortraitUpsideDown](Screen-autorotateToPortraitUpsideDown.md) | Enables auto-rotation to portrait, upside down. |
| [brightness](Screen-brightness.md) | Indicates the current brightness of the screen. |
| [currentResolution](Screen-currentResolution.md) | The current screen resolution (Read Only). |
| [cutouts](Screen-cutouts.md) | Returns a list of screen areas that do not display content (Read Only). |
| [dpi](Screen-dpi.md) | The current pixel density of the screen measured in dots-per-inch (DPI) (Read Only). |
| [fullScreen](Screen-fullScreen.md) | Enables full-screen mode for the application. |
| [fullScreenMode](Screen-fullScreenMode.md) | Set this property to one of the values in FullScreenMode to change the display mode of your application. |
| [height](Screen-height.md) | The current height of the screen window in pixels (Read Only). |
| [mainWindowDisplayInfo](Screen-mainWindowDisplayInfo.md) | The display information associated with the display that the main application window is on. |
| [mainWindowPosition](Screen-mainWindowPosition.md) | The position of the top left corner of the main window relative to the top left corner of the display. |
| [msaaSamples](Screen-msaaSamples.md) | Get the requested MSAA sample count of the screen buffer. |
| [orientation](Screen-orientation.md) | Specifies logical orientation of the screen. |
| [resolutions](Screen-resolutions.md) | Returns all full-screen resolutions that the monitor supports (Read Only). |
| [safeArea](Screen-safeArea.md) | Returns the safe area of the screen in pixels (Read Only). |
| [sleepTimeout](Screen-sleepTimeout.md) | A power-saving setting that lets the screen dim after a period of user inactivity. |
| [width](Screen-width.md) | The current width of the screen window in pixels (Read Only). |

### Static Methods

| Method | Description |
| --- | --- |
| [GetDisplayLayout](Screen.GetDisplayLayout.md) | Retrieves layout information about connected displays such as names, resolutions, and refresh rates. |
| [MoveMainWindowTo](Screen.MoveMainWindowTo.md) | Moves the main window to the specified position relative to the top left corner of the specified display. Position value is represented in pixels. Moving the window is an asynchronous operation, which can take multiple frames. |
| [SetMSAASamples](Screen.SetMSAASamples.md) | Sets the given number of MSAA samples for the screen buffer. |
| [SetResolution](Screen.SetResolution.md) | Switches the screen resolution and refresh rate if supported. |
