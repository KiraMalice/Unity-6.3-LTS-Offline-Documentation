---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PlayerSettings.Android-applicationEntry.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PlayerSettings.Android-applicationEntry.html"
source_sha256: 2db52805a9c96e49dbc460cae01e9c3350cc58432b096f17d417cced42367e11
---

# [PlayerSettings.Android](PlayerSettings.Android.md).applicationEntry

[Switch to Manual](../Manual/class-PlayerSettings.md "Go to PlayerSettings Component in the Manual")

## Declaration

```csharp
public static AndroidApplicationEntry applicationEntry;
```

### Description

Application entry classes to include.  
  
**Note:** You can specify multiple application entries for development purposes, this will cause two application icons to appear on Android device. You should always specify a **single entry** when publishing your app to a store.

Additional resources: [AndroidApplicationEntry](AndroidApplicationEntry.md).

```csharp
using UnityEngine;
using UnityEditor;
using UnityEditor.Build;
using UnityEditor.Build.Reporting;

class MyCustomBuildProcessor : IPreprocessBuildWithContext
{
    public int callbackOrder => 0;

    public void OnPreprocessBuild(BuildCallbackContext ctx)
    {
        PlayerSettings.Android.applicationEntry = AndroidApplicationEntry.Activity | AndroidApplicationEntry.GameActivity;
    }
}
```
