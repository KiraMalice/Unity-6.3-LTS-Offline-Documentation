---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Application.LoadLevelAsync.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Application.LoadLevelAsync.html"
source_sha256: 7eeba80d4a660c81cde5b792c9b28afad7e4c9830f3f4f70db97f04806a915a7
---

**Method group is Obsolete**

# [Application](Application.md).LoadLevelAsync

## Declaration

```csharp
Obsolete 


public static AsyncOperation LoadLevelAsync(int index);
```

## Declaration

```csharp
Obsolete 


public static AsyncOperation LoadLevelAsync(string levelName);
```

### Description

Loads the level asynchronously in the background.

Unity will completely load all assets and all objects in the Scene in a background loading thread.
This allows you to load new levels while still playing the current one, show a progress bar or
create a completely streaming world where you constantly load and unload different parts of the
world based on the player position, without any hiccups in game play.  
  
[AsyncOperation.isDone](AsyncOperation-isDone.md) variable from the resulting [AsyncOperation](AsyncOperation.md) can be used to query
if the level load has completed. The result of a LoadLevelAsync can also be used to **yield** in a coroutine.  
  
When building a player Unity automatically optimizes assets in such a way that LoadLevelAsync will
load them from disk linearly to avoid seek times. Note that background loading performance in the
Unity Editor is much lower than in the standalone build. In the Editor you might also
get more loading hiccups than in the player.  
  
Refer to [Order of execution for event functions](../Manual/execution-order.md) for more information regarding the calling sequence once a level is loaded.
Additional resources: [AsyncOperation](AsyncOperation.md), [Application.backgroundLoadingPriority](Application-backgroundLoadingPriority.md), Application.LoadLevel, Application.LoadLevelAdditive, Application.LoadLevelAdditiveAsync.
