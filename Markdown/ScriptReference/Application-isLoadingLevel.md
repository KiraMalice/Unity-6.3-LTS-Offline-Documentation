---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Application-isLoadingLevel.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Application-isLoadingLevel.html"
source_sha256: 5b634d8d3f738aae6608440e3724233dce843a54ee13a1240ec24e9629c1c3d2
---

**Method group is Obsolete**

# [Application](Application.md).isLoadingLevel

## Declaration

```csharp
Obsolete 

public static bool isLoadingLevel;
```

### Description

Is some level being loaded? (Read Only) (Obsolete).

Obsolete - please use the newer [SceneManager](SceneManagement.SceneManager.md) class to handle all Scene loading operations.  
  
[LoadLevel](Application.LoadLevel.md) and [LoadLevelAdditive](Application.LoadLevelAdditive.md) don't happen immediately - a new level is loaded after the
current game frame finishes. isLoadingLevel returns `true` if a level load was requested this frame already.  
  
Additional resources: [LoadLevel](Application.LoadLevel.md), [LoadLevelAdditive](Application.LoadLevelAdditive.md).
