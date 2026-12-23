---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Application.LoadLevelAdditiveAsync.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Application.LoadLevelAdditiveAsync.html"
source_sha256: a216e51a6adb68d294c9ff30017cc5898a77b2a847861d6c135f9e3fb13134fb
---

**Method group is Obsolete**

# [Application](Application.md).LoadLevelAdditiveAsync

## Declaration

```csharp
Obsolete 


public static AsyncOperation LoadLevelAdditiveAsync(int index);
```

## Declaration

```csharp
Obsolete 


public static AsyncOperation LoadLevelAdditiveAsync(string levelName);
```

### Description

Loads the level additively and asynchronously in the background.

Unlike [LoadLevelAsync](Application.LoadLevelAsync.md), LoadLevelAdditiveAsync does not destroy
objects in the current level. Objects from the new level are added to the
current Scene. This is useful for creating continuous virtual worlds, where more
content is loaded in as you walk through the environment.  
  
Unity will completely load all assets and all objects in the Scene in a background loading thread.
This allows you to create a completely streaming world where you constantly load and
unload different parts of the world based on the player position, without any hiccups in game play.  
  
[AsyncOperation.isDone](AsyncOperation-isDone.md) variable from the resulting [AsyncOperation](AsyncOperation.md) can be used to query
if the level load has completed. The result of a LoadLevelAdditiveAsync can also be used to **yield** in a coroutine.  
  
When building a player Unity automatically optimizes assets in such a way that LoadLevelAdditiveAsync will
load them from disk linearly to avoid seek times. Note that background loading performance in the
Unity Editor is much lower than in the standalone build. In the Editor you might also
get more loading hiccups than in the player.  
  
Refer to [Order of execution for event functions](../Manual/execution-order.md) for more information regarding the calling sequence once a level is loaded.  
  
Additional resources: [AsyncOperation](AsyncOperation.md), [Application.backgroundLoadingPriority](Application-backgroundLoadingPriority.md), Application.LoadLevelAdditive, Application.LoadLevel, Application.LoadLevelAsync.
