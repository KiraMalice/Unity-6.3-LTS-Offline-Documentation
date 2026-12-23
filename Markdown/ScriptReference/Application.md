---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Application.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Application.html"
source_sha256: c5bf98688dfa33d2ce2b6015c4a1bc1811e7f6fb6185e30075b06d9bdd444ecf
---

# Application

class in
UnityEngine

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

Provides access to application runtime data.

This class contains static methods for looking up information about and controlling the runtime data.

### Static Properties

| Property | Description |
| --- | --- |
| [absoluteURL](Application-absoluteURL.md) | The URL of the document. For WebGL, this is a web URL. For Android, iOS, or Universal Windows Platform (UWP) this is a deep link URL (Read Only). |
| [backgroundLoadingPriority](Application-backgroundLoadingPriority.md) | Priority of background loading thread. |
| [buildGUID](Application-buildGUID.md) | Returns a GUID for this build (Read Only). |
| [cloudProjectId](Application-cloudProjectId.md) | A unique cloud project identifier. It is unique for every project (Read Only). |
| [companyName](Application-companyName.md) | Returns application company name (Read Only). |
| [consoleLogPath](Application-consoleLogPath.md) | Returns the path to the console log file, or an empty string if the current platform does not support log files. |
| [dataPath](Application-dataPath.md) | Contains the path to the game data folder on the target device (Read Only). |
| [exitCancellationToken](Application-exitCancellationToken.md) | Cancellation token raised on exiting Play mode (Editor) or on quitting the application (Read Only). |
| [genuine](Application-genuine.md) | Returns false if application is altered in any way after it was built. |
| [genuineCheckAvailable](Application-genuineCheckAvailable.md) | Returns true if application integrity can be confirmed. |
| [identifier](Application-identifier.md) | Returns the application identifier at runtime. |
| [installerName](Application-installerName.md) | Returns the name of the store or package that installed the application (Read Only). |
| [installMode](Application-installMode.md) | Returns application install mode (Read Only). |
| [internetReachability](Application-internetReachability.md) | Returns the type of internet reachability currently possible on the device. |
| [isBatchMode](Application-isBatchMode.md) | Returns true when Unity is launched with the -batchmode flag from the command line (Read Only). |
| [isConsolePlatform](Application-isConsolePlatform.md) | Is the current Runtime platform a known console platform. |
| [isEditor](Application-isEditor.md) | Whether the game is running inside the Unity Editor (Read Only). |
| [isFocused](Application-isFocused.md) | Whether the Player currently has focus (Read Only). |
| [isMobilePlatform](Application-isMobilePlatform.md) | Identifies whether the current Runtime platform is a known mobile platform. |
| [isPlaying](Application-isPlaying.md) | Returns true when called in any kind of built Player, or when called in the Editor in Play mode (Read Only). |
| [persistentDataPath](Application-persistentDataPath.md) | Contains the path to a persistent data directory (Read-only). |
| [platform](Application-platform.md) | Returns the platform the game is running on (Read Only). |
| [productName](Application-productName.md) | Returns application product name (Read Only). |
| [runInBackground](Application-runInBackground.md) | Determines whether the Player should run when the application is in the background |
| [sandboxType](Application-sandboxType.md) | Returns application running in a sandbox environment (Read-only). |
| [streamingAssetsPath](Application-streamingAssetsPath.md) | The path to the StreamingAssets folder (Read Only). |
| [systemLanguage](Application-systemLanguage.md) | The language in which the user's operating system is running in. |
| [targetFrameRate](Application-targetFrameRate.md) | Specifies the target frame rate at which Unity tries to render your application. |
| [temporaryCachePath](Application-temporaryCachePath.md) | Contains the path to a temporary data / cache directory (Read Only). |
| [unityVersion](Application-unityVersion.md) | The version of the Unity runtime used to play the content. |
| [version](Application-version.md) | Returns application version number (Read Only). |

### Static Methods

| Method | Description |
| --- | --- |
| [CanStreamedLevelBeLoaded](Application.CanStreamedLevelBeLoaded.md) | Checks if the built scene can be loaded. |
| [GetStackTraceLogType](Application.GetStackTraceLogType.md) | Get stack trace logging options. The default value is StackTraceLogType.ScriptOnly. |
| [HasProLicense](Application.HasProLicense.md) | Is Unity activated with the Pro license? |
| [HasUserAuthorization](Application.HasUserAuthorization.md) | Check if the user has authorized use of the webcam or microphone on iOS and WebGL. |
| [IsPlaying](Application.IsPlaying.md) | Returns true if the given object is part of the playing world either in any kind of built Player or in Play Mode. |
| [OpenURL](Application.OpenURL.md) | Opens the URL specified, subject to the permissions and limitations of your app’s current platform and environment. |
| [Quit](Application.Quit.md) | Quits the player application. |
| [RequestAdvertisingIdentifierAsync](Application.RequestAdvertisingIdentifierAsync.md) | Request an advertising ID for iOS and UWP. |
| [RequestUserAuthorization](Application.RequestUserAuthorization.md) | Request authorization to use the webcam or microphone on iOS, and the webcam only on WebGL. |
| [SetStackTraceLogType](Application.SetStackTraceLogType.md) | Set stack trace logging options. The default value is StackTraceLogType.ScriptOnly. |
| [Unload](Application.Unload.md) | Unloads the Unity Player. |

### Events

| Event | Description |
| --- | --- |
| [deepLinkActivated](Application-deepLinkActivated.md) | This event is raised when an application running on Android, iOS, or the Universal Windows Platform (UWP) is activated using a deep link URL. |
| [focusChanged](Application-focusChanged.md) | Defines the delegate to use to register for events in which the focus gained or lost. |
| [logMessageReceived](Application-logMessageReceived.md) | Event that is fired if a log message is received. |
| [logMessageReceivedThreaded](Application-logMessageReceivedThreaded.md) | Event that is fired if a log message is received. |
| [lowMemory](Application-lowMemory.md) | The Application.\_lowMemory event occurs when your application receives a low-memory notification from the device it is running on. |
| [memoryUsageChanged](Application-memoryUsageChanged.md) | Informs about significant changes in the application's memory usage. |
| [onBeforeRender](Application-onBeforeRender.md) | An event that is invoked every frame, on all platforms, immediately before rendering. |
| [quitting](Application-quitting.md) | Unity raises this event when the Player application is quitting. |
| [unloading](Application-unloading.md) | Unity raises this event when the Player is unloading. |
| [wantsToQuit](Application-wantsToQuit.md) | Unity raises this event when the Player application wants to quit. |

### Delegates

| Delegate | Description |
| --- | --- |
| [AdvertisingIdentifierCallback](Application.AdvertisingIdentifierCallback.md) | Delegate method for fetching advertising ID. |
| [LogCallback](Application.LogCallback.md) | Use this delegate type with Application.logMessageReceived or Application.logMessageReceivedThreaded to monitor what gets logged. |
| [LowMemoryCallback](Application.LowMemoryCallback.md) | This is the delegate function when a mobile device notifies of low memory. |
| [MemoryUsageChangedCallback](Application.MemoryUsageChangedCallback.md) | A delegate for the Application.memoryUsageChanged vent. |
