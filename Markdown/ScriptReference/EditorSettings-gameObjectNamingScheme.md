---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorSettings-gameObjectNamingScheme.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorSettings-gameObjectNamingScheme.html"
source_sha256: 8d9a011dde6ea6e22cbc15c4a2d66ba9f8fc8af313acaccbfb3ee68015e95e17
---

# [EditorSettings](EditorSettings.md).gameObjectNamingScheme

## Declaration

```csharp
public static EditorSettings.NamingScheme gameObjectNamingScheme;
```

### Description

Indicates which naming scheme to use for duplicated GameObjects.

When a GameObject is duplicated or instantiated, Unity copies the original GameObject's name and appends it with successive numbers. Unity supports several naming schemes, with the default being [EditorSettings.NamingScheme.SpaceParenthesis](EditorSettings.NamingScheme.SpaceParenthesis.md).  
  
For example, when a GameObject named "Prefab" its duplicated or instantiated, Unity names it "Prefab (1)", and then "Prefab (2)" if it is duplicated or instantiated again.  
  
Additional resources: [NamingScheme](EditorSettings.NamingScheme.md), [gameObjectNamingDigits](EditorSettings-gameObjectNamingDigits.md), [assetNamingUsesSpace](EditorSettings-assetNamingUsesSpace.md).
