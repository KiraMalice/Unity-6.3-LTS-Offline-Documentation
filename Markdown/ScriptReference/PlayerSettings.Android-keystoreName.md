---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PlayerSettings.Android-keystoreName.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PlayerSettings.Android-keystoreName.html"
source_sha256: 43b778f511f5c645ca043aeb1c32b91ec5b352640e54354c3bc0b4b2d5dbe484
---

# [PlayerSettings.Android](PlayerSettings.Android.md).keystoreName

[Switch to Manual](../Manual/class-PlayerSettings.md "Go to PlayerSettings Component in the Manual")

## Declaration

```csharp
public static string keystoreName;
```

### Description

Contains the path to the Android keystore file.

To set the keystore file path, specify an absolute path or a relative path to your Unity project's location. If you provide an absolute or a relative path to the keystore file within your project folder, Unity stores it as a relative path to the project. If you provide an absolute path to the keystore file inside the dedicated keystore location, Unity stores it as a relative path to the dedicated location. All other absolute paths are stored as specified.  
  
**Note:** Unity doesn't support setting a keystore file path relative to the dedicated keystore location through C# script.  
  
When you access the keystore value, Unity returns the path as displayed in the Project Keystore section of the Player settings window. If the keystore file is stored in the Unity project or a dedicated keystore location, Unity returns a relative path. It is not possible to determine if the path is relative to the Unity project or dedicated keystore location. If the keystore file is stored in any other folder location, Unity returns an absolute path.  
  
For a detailed code example, refer to the [useCustomKeystore](PlayerSettings.Android-useCustomKeystore.md) API documentation.
