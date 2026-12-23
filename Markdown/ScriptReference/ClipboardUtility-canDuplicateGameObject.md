---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ClipboardUtility-canDuplicateGameObject.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ClipboardUtility-canDuplicateGameObject.html"
source_sha256: f5c71402dbcae1c2e6bedb690672563b8ee1b8abc0f76b82c6860fab267316e0
---

# [ClipboardUtility](ClipboardUtility.md).canDuplicateGameObject

## Declaration

```csharp
public static Func<GameObject,bool> canDuplicateGameObject;
```

### Description

Optional filtering functions invoked to determine if a GameObject can be duplicated before any action is taken.

All registered delegates of canDuplicateGameObject will be evaluated and must return true for a GameObject to be duplicated. [Selection.gameObjects](Selection-gameObjects.md) will be updated with the GameObjects that successfully passed the filtering functions.  
  
Subscribe to the [rejectedGameObjects](ClipboardUtility-rejectedGameObjects.md) event to receive a callback, providing an array of GameObjects that failed one or more of the filtering functions.
