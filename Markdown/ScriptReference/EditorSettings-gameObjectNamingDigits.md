---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorSettings-gameObjectNamingDigits.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorSettings-gameObjectNamingDigits.html"
source_sha256: 3b69b9dc58b6c112374cfdb724b5c8444f0e83bdf28bab5f035c68be46c3b906
---

# [EditorSettings](EditorSettings.md).gameObjectNamingDigits

## Declaration

```csharp
public static int gameObjectNamingDigits;
```

### Description

Indicates the amount of digits to use for the numbers in a duplicated GameoObject's name.

By default, Unity adds successive numbers to a duplicated GameObject's name. `gameObjectNamingDigits` sets the minimum amount of digits in the numbers.  
  
For example, setting [EditorSettings.gameObjectNamingDigits](EditorSettings-gameObjectNamingDigits.md) to 3 results in instances of "Prefab" being named "Prefab (001)", "Prefab (002)" and so on.  
  
Additional resources: [NamingScheme](EditorSettings.NamingScheme.md), [gameObjectNamingScheme](EditorSettings-gameObjectNamingScheme.md), [assetNamingUsesSpace](EditorSettings-assetNamingUsesSpace.md).
