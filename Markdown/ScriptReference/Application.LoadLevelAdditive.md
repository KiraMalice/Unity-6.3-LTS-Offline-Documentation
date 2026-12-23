---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Application.LoadLevelAdditive.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Application.LoadLevelAdditive.html"
source_sha256: 8de96dad57cfcba8ae7deed55cbc5782098f72618942b61a4f754703e1518508
---

**Method group is Obsolete**

# [Application](Application.md).LoadLevelAdditive

## Declaration

```csharp
Obsolete 


public static void LoadLevelAdditive(int index);
```

## Declaration

```csharp
Obsolete 


public static void LoadLevelAdditive(string name);
```

### Description

Loads a level additively.

Unlike [LoadLevel](Application.LoadLevel.md), LoadLevelAdditive does not destroy objects in the current level. Objects from the new
level are added to the current Scene. This is useful for creating continuous virtual worlds, where more
content is loaded in as you walk through the environment.  
  
LoadLevelAdditive adds new objects in the beginning of the next frame at the Inititialization stage prior to the first [MonoBehaviour.FixedUpdate](MonoBehaviour.FixedUpdate.md) call (refer to [Order of execution for event functions](../Manual/execution-order.md)).  
  
Additional resources: [AsyncOperation](AsyncOperation.md), [Application.backgroundLoadingPriority](Application-backgroundLoadingPriority.md), Application.LoadLevelAdditiveAsync, Application.LoadLevel, Application.LoadLevelAsync.
