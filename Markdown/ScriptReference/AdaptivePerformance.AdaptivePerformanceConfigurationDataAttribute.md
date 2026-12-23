---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AdaptivePerformance.AdaptivePerformanceConfigurationDataAttribute.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AdaptivePerformance.AdaptivePerformanceConfigurationDataAttribute.html"
source_sha256: 2839eda813295fcdc1acc02a5de45f6b462bd208c20e44fd9ee6cf25ec36693d
---

# AdaptivePerformanceConfigurationDataAttribute

class in
UnityEngine.AdaptivePerformance

/

Implemented in:[UnityEngine.AdaptivePerformanceModule](UnityEngine.AdaptivePerformanceModule.md)

## Declaration

```csharp

```

### Description

This attribute is used to tag classes as providing build settings support for an Adaptive Performance provider. The unified setting system
will present the settings as an inspectable object in the Project Settings window using the built-in inspector UI.  
  
 The implementor of the settings is able to create their own custom UI and the Project Settings system will use that UI in
place of the build-in one in the Inspector. See the [Extending the Editor](https://docs.unity3d.com/Manual/ExtendingTheEditor.html)
page in the Unity Manual for more information.

### Properties

| Property | Description |
| --- | --- |
| [buildSettingsKey](AdaptivePerformance.AdaptivePerformanceConfigurationDataAttribute-buildSettingsKey.md) | The key used to store the singleton instance of these settings within EditorBuildSettings. |
| [displayName](AdaptivePerformance.AdaptivePerformanceConfigurationDataAttribute-displayName.md) | The display name that the user sees in the Project Settings window. |

### Constructors

| Constructor | Description |
| --- | --- |
| [AdaptivePerformanceConfigurationDataAttribute](AdaptivePerformance.AdaptivePerformanceConfigurationDataAttribute-ctor.md) | Constructor for attribute |
