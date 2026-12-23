---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Device.Application.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Device.Application.html"
source_sha256: 36dcf188e62af25c22b199674c1f4117f209920ec9ba91d6c4b193a24f970f4b
---

# Application

class in
UnityEngine.Device

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

Access to platform-specific application runtime data.

This class has the same functionality as [Application](Application.md) and also mimics platform-specific behavior in the Unity Editor. Use it together with the Device Simulator to test platform-specific behaviors inside the Editor. Outside of the Editor, this class behaves exactly like the [Application](Application.md) class. Unity strips all simulation capabilities during the build process. Use the original [Application](Application.md) class if you work directly with the Unity Editor (for example, to create a custom Editor tool) and you don't need to use any simulated values.

### Static Properties

| Property | Description |
| --- | --- |
| [absoluteURL](Device.Application-absoluteURL.md) | This has the same functionality as Application.absoluteURL. At the moment, the Device Simulator doesn't support simulation of this property. |
| [backgroundLoadingPriority](Device.Application-backgroundLoadingPriority.md) | This has the same functionality as Application.backgroundLoadingPriority. At the moment, the Device Simulator doesn't support simulation of this property. |
| [buildGUID](Device.Application-buildGUID.md) | This has the same functionality as Application.buildGUID. At the moment, the Device Simulator doesn't support simulation of this property. |
| [cloudProjectId](Device.Application-cloudProjectId.md) | This has the same functionality as Application.cloudProjectId. At the moment, the Device Simulator doesn't support simulation of this property. |
| [companyName](Device.Application-companyName.md) | This has the same functionality as Application.companyName. At the moment, the Device Simulator doesn't support simulation of this property. |
| [consoleLogPath](Device.Application-consoleLogPath.md) | This has the same functionality as Application.consoleLogPath. At the moment, the Device Simulator doesn't support simulation of this property. |
| [dataPath](Device.Application-dataPath.md) | This has the same functionality as Application.dataPath. At the moment, the Device Simulator doesn't support simulation of this property. |
| [exitCancellationToken](Device.Application-exitCancellationToken.md) | Cancellation token raised on exiting play mode (editor) or on quitting the application (Read Only). |
| [genuine](Device.Application-genuine.md) | This has the same functionality as Application.genuine. At the moment, the Device Simulator doesn't support simulation of this property. |
| [genuineCheckAvailable](Device.Application-genuineCheckAvailable.md) | This has the same functionality as Application.genuineCheckAvailable. At the moment, the Device Simulator doesn't support simulation of this property. |
| [identifier](Device.Application-identifier.md) | This has the same functionality as Application.identifier. At the moment, the Device Simulator doesn't support simulation of this property. |
| [installerName](Device.Application-installerName.md) | This has the same functionality as Application.installerName. At the moment, the Device Simulator doesn't support simulation of this property. |
| [installMode](Device.Application-installMode.md) | This has the same functionality as Application.installMode. At the moment, the Device Simulator doesn't support simulation of this property. |
| [internetReachability](Device.Application-internetReachability.md) | This has the same functionality as Application.internetReachability and also mimics platform-specific behavior in the Unity Editor. |
| [isBatchMode](Device.Application-isBatchMode.md) | This has the same functionality as Application.isBatchMode. At the moment, the Device Simulator doesn't support simulation of this property. |
| [isConsolePlatform](Device.Application-isConsolePlatform.md) | This has the same functionality as Application.isConsolePlatform and also mimics platform-specific behavior in the Unity Editor. |
| [isEditor](Device.Application-isEditor.md) | This has the same functionality as Application.isEditor and also mimics platform-specific behavior in the Unity Editor. |
| [isFocused](Device.Application-isFocused.md) | This has the same functionality as Application.isFocused. At the moment, the Device Simulator doesn't support simulation of this property. |
| [isMobilePlatform](Device.Application-isMobilePlatform.md) | This has the same functionality as Application.isMobilePlatform and also mimics platform-specific behavior in the Unity Editor. |
| [isPlaying](Device.Application-isPlaying.md) | This has the same functionality as Application.isPlaying. At the moment, the Device Simulator doesn't support simulation of this property. |
| [persistentDataPath](Device.Application-persistentDataPath.md) | This has the same functionality as Application.persistentDataPath. At the moment, the Device Simulator doesn't support simulation of this property. |
| [platform](Device.Application-platform.md) | This has the same functionality as Application.platform and also mimics platform-specific behavior in the Unity Editor. |
| [productName](Device.Application-productName.md) | This has the same functionality as Application.productName. At the moment, the Device Simulator doesn't support simulation of this property. |
| [runInBackground](Device.Application-runInBackground.md) | This has the same functionality as Application.runInBackground. At the moment, the Device Simulator doesn't support simulation of this property. |
| [sandboxType](Device.Application-sandboxType.md) | This has the same functionality as Application.sandboxType. At the moment, the Device Simulator doesn't support simulation of this property. |
| [streamingAssetsPath](Device.Application-streamingAssetsPath.md) | This has the same functionality as Application.streamingAssetsPath. At the moment, the Device Simulator doesn't support simulation of this property. |
| [systemLanguage](Device.Application-systemLanguage.md) | This has the same functionality as Application.systemLanguage and also mimics platform-specific behavior in the Unity Editor. |
| [targetFrameRate](Device.Application-targetFrameRate.md) | This has the same functionality as Application.targetFrameRate. At the moment, the Device Simulator doesn't support simulation of this property. |
| [temporaryCachePath](Device.Application-temporaryCachePath.md) | This has the same functionality as Application.temporaryCachePath. At the moment, the Device Simulator doesn't support simulation of this property. |
| [unityVersion](Device.Application-unityVersion.md) | This has the same functionality as Application.unityVersion. At the moment, the Device Simulator doesn't support simulation of this property. |
| [version](Device.Application-version.md) | This has the same functionality as Application.version. At the moment, the Device Simulator doesn't support simulation of this property. |

### Static Methods

| Method | Description |
| --- | --- |
| [CanStreamedLevelBeLoaded](Device.Application.CanStreamedLevelBeLoaded.md) | This has the same functionality as Application.CanStreamedLevelBeLoaded. At the moment, the Device Simulator doesn't support simulation of this method. |
| [GetStackTraceLogType](Device.Application.GetStackTraceLogType.md) | This has the same functionality as Application.GetStackTraceLogType. At the moment, the Device Simulator doesn't support simulation of this method. |
| [HasProLicense](Device.Application.HasProLicense.md) | This has the same functionality as Application.HasProLicense. At the moment, the Device Simulator doesn't support simulation of this method. |
| [HasUserAuthorization](Device.Application.HasUserAuthorization.md) | This has the same functionality as Application.HasUserAuthorization. At the moment, the Device Simulator doesn't support simulation of this method. |
| [IsPlaying](Device.Application.IsPlaying.md) | This has the same functionality as Application.IsPlaying. At the moment, the Device Simulator doesn't support simulation of this method. |
| [OpenURL](Device.Application.OpenURL.md) | This has the same functionality as Application.OpenURL. At the moment, the Device Simulator doesn't support simulation of this method. |
| [Quit](Device.Application.Quit.md) | This has the same functionality as Application.Quit. At the moment, the Device Simulator doesn't support simulation of this method. |
| [RequestAdvertisingIdentifierAsync](Device.Application.RequestAdvertisingIdentifierAsync.md) | This has the same functionality as Application.RequestAdvertisingIdentifierAsync. At the moment, the Device Simulator doesn't support simulation of this method. |
| [RequestUserAuthorization](Device.Application.RequestUserAuthorization.md) | This has the same functionality as Application.RequestUserAuthorization. At the moment, the Device Simulator doesn't support simulation of this method. |
| [SetStackTraceLogType](Device.Application.SetStackTraceLogType.md) | This has the same functionality as Application.SetStackTraceLogType. At the moment, the Device Simulator doesn't support simulation of this method. |
| [Unload](Device.Application.Unload.md) | This has the same functionality as Application.Unload. At the moment, the Device Simulator doesn't support simulation of this method. |

### Events

| Event | Description |
| --- | --- |
| [deepLinkActivated](Device.Application-deepLinkActivated.md) | This has the same functionality as Application.deepLinkActivated. At the moment, the Device Simulator doesn't support simulation of this event. |
| [focusChanged](Device.Application-focusChanged.md) | This has the same functionality as Application.focusChanged. At the moment, the Device Simulator doesn't support simulation of this event. |
| [logMessageReceived](Device.Application-logMessageReceived.md) | This has the same functionality as Application.logMessageReceived. At the moment, the Device Simulator doesn't support simulation of this event. |
| [logMessageReceivedThreaded](Device.Application-logMessageReceivedThreaded.md) | This has the same functionality as Application.logMessageReceivedThreaded. At the moment, the Device Simulator doesn't support simulation of this event. |
| [lowMemory](Device.Application-lowMemory.md) | This has the same functionality as Application.lowMemory and also mimics platform-specific behavior in the Unity Editor. |
| [memoryUsageChanged](Device.Application-memoryUsageChanged.md) | This has the same functionality as Application.memoryUsageChanged. |
| [onBeforeRender](Device.Application-onBeforeRender.md) | This has the same functionality as Application.onBeforeRender. At the moment, the Device Simulator doesn't support simulation of this event. |
| [quitting](Device.Application-quitting.md) | This has the same functionality as Application.quitting. At the moment, the Device Simulator doesn't support simulation of this event. |
| [unloading](Device.Application-unloading.md) | This has the same functionality as Application.unloading. At the moment, the Device Simulator doesn't support simulation of this event. |
| [wantsToQuit](Device.Application-wantsToQuit.md) | This has the same functionality as Application.wantsToQuit. At the moment, the Device Simulator doesn't support simulation of this event. |
