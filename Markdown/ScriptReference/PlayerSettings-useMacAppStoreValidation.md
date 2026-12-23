---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PlayerSettings-useMacAppStoreValidation.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PlayerSettings-useMacAppStoreValidation.html"
source_sha256: f94b20d259eef75b3e782020938c2e29e1cd53d2e3fa647d4a972b06e8957d20
---

# [PlayerSettings](PlayerSettings.md).useMacAppStoreValidation

[Switch to Manual](../Manual/class-PlayerSettings.md "Go to PlayerSettings Component in the Manual")

## Declaration

```csharp
public static bool useMacAppStoreValidation;
```

### Description

Enable receipt validation for the Mac App Store.

When enabled, your game will only run when it has a valid receipt from the Mac App Store. Use `useMacAppStoreValidation` when submitting games to Apple for publishing on the App Store. This ensures users can only run the game on the computer it was purchased on.  
  
**Note**: `useMacAppStoreValidation` doesn't implement any strong copy protection. Any potential crack against one Unity game might work against any other Unity content. For this reason, it's recommended to implement your own receipt validation code using [plug-ins](../Manual/Plugins.md). As Apple requires plug-in validation to happen before showing the screen setup dialog, you must still enable this check, or Apple might reject your submission.
