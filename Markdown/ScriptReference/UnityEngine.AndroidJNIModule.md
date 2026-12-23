---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UnityEngine.AndroidJNIModule.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UnityEngine.AndroidJNIModule.html"
source_sha256: 240e11befe1e2b11d0754e3a60fe29da565f10387c20ca8058086007e816742a
---

# UnityEngine.AndroidJNIModule

## Declaration

```csharp

```

### Description

AndroidJNI module allows you to call Java code.

Additional resources: [Best practices for calling Java/Kotlin code](../Manual/android-call-java-kotlin-code-best-practices.md)

### Classes

| Class | Description |
| --- | --- |
| [AndroidApplication](Android.AndroidApplication.md) | Use this class to access the runtime data of your Android application. |
| [AndroidAssetPackInfo](Android.AndroidAssetPackInfo.md) | Represents the download progress of a single Android asset pack. |
| [AndroidAssetPacks](Android.AndroidAssetPacks.md) | Provides methods for handling Android asset packs. |
| [AndroidAssetPackState](Android.AndroidAssetPackState.md) | Represents the state of a single Android asset pack. |
| [AndroidAssetPackUseMobileDataRequestResult](Android.AndroidAssetPackUseMobileDataRequestResult.md) | Represents the choice of an end user that indicates if your application can use mobile data to download Android asset packs. |
| [AndroidConfiguration](Android.AndroidConfiguration.md) | Use this class to retrieve device specific configuration information. |
| [AndroidDevice](Android.AndroidDevice.md) | Interface into Android specific functionality. |
| [AndroidGame](Android.AndroidGame.md) | Provides methods and properties for accessing different Android game APIs. |
| [AndroidJavaClass](AndroidJavaClass.md) | AndroidJavaClass is the Unity representation of a generic instance of java.lang.Class. |
| [AndroidJavaObject](AndroidJavaObject.md) | AndroidJavaObject is the Unity representation of a generic instance of java.lang.Object. |
| [AndroidJavaProxy](AndroidJavaProxy.md) | This class can be used to implement any java interface. Any java vm method invocation matching the interface on the proxy object will automatically be passed to the c# implementation. |
| [AndroidJNI](AndroidJNI.md) | 'Raw' JNI interface to Android Java VM from Unity scripting (C#).Note: Using raw JNI functions requires advanced knowledge of the Android Java Native Interface (JNI). Please take note. |
| [AndroidJNIHelper](AndroidJNIHelper.md) | Helper interface for JNI interaction; signature creation and method lookups.Note: Using raw JNI functions requires advanced knowledge of the Android Java Native Interface (JNI). Please take note. |
| [AndroidLocale](Android.AndroidLocale.md) | Use this class to retrieve the language and region preferences set on the device. |
| [ApplicationExitInfoProvider](Android.ApplicationExitInfoProvider.md) | Access point to get the list of ApplicationExitInfo records with the reasons for the most recent application terminations. |
| [DiagnosticsReporting](Android.DiagnosticsReporting.md) | Class with options for reporting diagnostics information to the Android system. |
| [DownloadAssetPackAsyncOperation](Android.DownloadAssetPackAsyncOperation.md) | Represents an asynchronous Android asset pack download operation. AndroidAssetPacks.DownloadAssetPackAsync returns an instance of this class. |
| [GetAssetPackStateAsyncOperation](Android.GetAssetPackStateAsyncOperation.md) | Represents an asynchronous Android asset pack state request operation. AndroidAssetPacks.GetAssetPackStateAsync returns an instance of this class. |
| [PermissionCallbacks](Android.PermissionCallbacks.md) | Contains callbacks invoked when permission request is executed using Permission.RequestUserPermission. |
| [RequestToUseMobileDataAsyncOperation](Android.RequestToUseMobileDataAsyncOperation.md) | Represents an asynchronous operation that requests to use mobile data to download Android asset packs. |

### Structs

| Struct | Description |
| --- | --- |
| [JNINativeMethod](JNINativeMethod.md) | Defines a single method to register with a Java class using AndroidJNI.RegisterNatives. |
| [Permission](Android.Permission.md) | Structure describing a permission that requires user authorization. |

### Enumerations

| Enumeration | Description |
| --- | --- |
| [AndroidAssetPackError](Android.AndroidAssetPackError.md) | Values that indicate the type of Android asset pack error when the status is either AndroidAssetPackStatus.Failed or AndroidAssetPackStatus.Unknown. |
| [AndroidAssetPackStatus](Android.AndroidAssetPackStatus.md) | Values that indicate the status of an Android asset pack. |
| [AndroidColorModeHdr](Android.AndroidColorModeHdr.md) | Options to indicate whether the screen can display a wide range brightness levels. |
| [AndroidColorModeWideColorGamut](Android.AndroidColorModeWideColorGamut.md) | Options to indicate whether the screen can display wide range of color gamut or not. |
| [AndroidGameMode](Android.AndroidGameMode.md) | Options for the available game modes that AndroidGame.GameMode can return. |
| [AndroidGameState](Android.AndroidGameState.md) | Options for the available game states that you can pass to AndroidGame.SetGameState or you can set as a current game state mode to be used for Automated game state hinting in Unity using AndroidGame.Automatic.SetGameState method. |
| [AndroidHardwareKeyboardHidden](Android.AndroidHardwareKeyboardHidden.md) | Options to indicate whether the physical keyboard is available. |
| [AndroidHardwareType](Android.AndroidHardwareType.md) | AndroidHardwareType describes the type of Android device on which the app is running. |
| [AndroidKeyboard](Android.AndroidKeyboard.md) | Options to indicate the type of keyboard the device is using. |
| [AndroidKeyboardHidden](Android.AndroidKeyboardHidden.md) | Options to indicate whether any keyboard is available for use on the device. |
| [AndroidNavigation](Android.AndroidNavigation.md) | Options to indicate the type of navigation methods used on the device. |
| [AndroidNavigationHidden](Android.AndroidNavigationHidden.md) | Options to indicate whether the 5-way or DPAD navigation methods are available on the device. |
| [AndroidOrientation](Android.AndroidOrientation.md) | Options to indicate the orientation of the screen. |
| [AndroidScreenLayoutDirection](Android.AndroidScreenLayoutDirection.md) | Options to indicate the screen layout direction. |
| [AndroidScreenLayoutLong](Android.AndroidScreenLayoutLong.md) | Options to indicate whether the aspect ratio of the screen is taller or wider than normal. |
| [AndroidScreenLayoutRound](Android.AndroidScreenLayoutRound.md) | Options to indicate whether the screen shape is rounded or not. |
| [AndroidScreenLayoutSize](Android.AndroidScreenLayoutSize.md) | Options to indicate the size of the device screen. |
| [AndroidTouchScreen](Android.AndroidTouchScreen.md) | Options to indicate whether the device supports touchscreen. |
| [AndroidUIModeNight](Android.AndroidUIModeNight.md) | Options to indicate whether the device screen is in a special mode, such as a night mode. |
| [AndroidUIModeType](Android.AndroidUIModeType.md) | Options to indicate the user interface mode of the device. |
| [ExitReason](Android.ExitReason.md) | The reason code for termination of the process. |
| [ProcessImportance](Android.ProcessImportance.md) | Indicates the relative importance level that the system assigns to the process. These levels are represented by constants. The constants are numbered in such a way that more important values are always smaller than the less important values. |
