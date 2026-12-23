---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AndroidDisplayOptions.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AndroidDisplayOptions.html"
source_sha256: 5f9586c80d04efc4aa537f2be35e782e036d1bd4b6139edf1f26c86ee309fcbe
---

# AndroidDisplayOptions

enumeration

## Declaration

```csharp

```

### Description

Options to configure how your application renders on Android devices.

Set the value of this enum to [displayOptions](PlayerSettings.Android-displayOptions.md) property.

```csharp
// This example demonstrates how to disable the default rendering behavior for secondary screens
using UnityEditor;
using UnityEditor.Build;
using UnityEditor.Build.Reporting;
using UnityEngine;
class MyCustomBuildProcessor : IPreprocessBuildWithReport
{
    public int callbackOrder => 0;
    public void OnPreprocessBuild(BuildReport report)
    {
        PlayerSettings.Android.displayOptions = AndroidDisplayOptions.None;
    }
}
```

### Properties

| Property | Description |
| --- | --- |
| [None](AndroidDisplayOptions.None.md) | Disables any configurations for rendering the application. |
| [DetectPresentationDisplay](AndroidDisplayOptions.DetectPresentationDisplay.md) | The Unity Player automatically renders the camera output on a secondary screen. |
