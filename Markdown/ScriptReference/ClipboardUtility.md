---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ClipboardUtility.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ClipboardUtility.html"
source_sha256: 5705f4f2948f2829643ada961f396c342d7ca41c4bbcf2150a72352c221763d8
---

# ClipboardUtility

class in
UnityEditor

## Declaration

```csharp

```

### Description

A class containing methods to assist with clipboard operations.

### Static Properties

| Property | Description |
| --- | --- |
| [canCopyGameObject](ClipboardUtility-canCopyGameObject.md) | Optional filtering functions invoked to determine if a GameObject can be copied before any action is taken. |
| [canCutGameObject](ClipboardUtility-canCutGameObject.md) | Optional filtering functions invoked to determine if a GameObject can be cut before any action is taken. |
| [canDuplicateGameObject](ClipboardUtility-canDuplicateGameObject.md) | Optional filtering functions invoked to determine if a GameObject can be duplicated before any action is taken. |

### Events

| Event | Description |
| --- | --- |
| [copyingGameObjects](ClipboardUtility-copyingGameObjects.md) | Event triggered before the selected GameObjects are copied to the clipboard. |
| [cuttingGameObjects](ClipboardUtility-cuttingGameObjects.md) | Event triggered before the selected GameObjects are cut to the clipboard. |
| [duplicatedGameObjects](ClipboardUtility-duplicatedGameObjects.md) | Event triggered after GameObjects have been duplicated. |
| [duplicatingGameObjects](ClipboardUtility-duplicatingGameObjects.md) | Event triggered before GameObjects are about to be duplicated. |
| [pastedGameObjects](ClipboardUtility-pastedGameObjects.md) | Event triggered after GameObjects are pasted from the clipboard. |
| [rejectedGameObjects](ClipboardUtility-rejectedGameObjects.md) | Event triggered after the filtering process of canCopyGameObject, canCutGameObject or canDuplicateGameObject receiving an array of GameObjects which did not pass the filtering functions. |
