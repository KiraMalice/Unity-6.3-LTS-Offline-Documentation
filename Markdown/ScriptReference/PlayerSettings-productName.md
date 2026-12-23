---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PlayerSettings-productName.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PlayerSettings-productName.html"
source_sha256: e28c03db19e739d2ac61c5d0bd4dba1a705ec15ad619ee350cf5fbf8aeeb5a64
---

# [PlayerSettings](PlayerSettings.md).productName

[Switch to Manual](../Manual/class-PlayerSettings.md "Go to PlayerSettings Component in the Manual")

## Declaration

```csharp
public static string productName;
```

### Description

The name of your product.

Define the name of your application. The product name appears as the application title in various places, such as the home screen on mobile, window titles on desktop, and system UIs. `PlayerSettings.productName` is also used to locate the preferences file and define file names for the built Player.

```csharp
// Save this code in the Editor folder of your Project. When you save, Unity compiles this script and changes the settings. 

using UnityEditor;

[InitializeOnLoad]
public static class SetProductNameAutomatically
{
    static SetProductNameAutomatically()
    {
// Replace with your desired product name.
        PlayerSettings.productName = "My New Game"; 
        UnityEngine.Debug.Log("Product name set to: " + PlayerSettings.productName);
    }
}
```
