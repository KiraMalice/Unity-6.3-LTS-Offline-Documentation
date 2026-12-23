---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PlayerSettings-strictShaderVariantMatching.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PlayerSettings-strictShaderVariantMatching.html"
source_sha256: da06cac1ecc5376f7242a75446f046aef966a6684099366a272b19a579bc581c
---

# [PlayerSettings](PlayerSettings.md).strictShaderVariantMatching

[Switch to Manual](../Manual/class-PlayerSettings.md "Go to PlayerSettings Component in the Manual")

## Declaration

```csharp
public static bool strictShaderVariantMatching;
```

### Description

Enable strict shader variant matching in the player.

If you enable strict shader variant matching, Unity tries to find an exact match for the combination of enabled local shader keywords and global keyword overrides. If such a variant doesn't exist, Unity uses the error shader and displays an error in the Console. The error states which shader and combination of keywords caused the issue.
Otherwise, Unity silently picks the variant that is closest to the requested set of keywords.
