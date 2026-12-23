---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.NavigationMoveEvent-move.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.NavigationMoveEvent-move.html"
source_sha256: 05bb728f600cfa515f0482bbdbe5876dd0b850da7229735fc19665b0ccf1be25
---

# [NavigationMoveEvent](UIElements.NavigationMoveEvent.md).move

## Declaration

```csharp
public Vector2 move;
```

### Description

The move vector, if applicable.

This information is not guaranteed to be available through all input sources that can generate
NavigationMoveEvents. UI Toolkit standard controls should never depend on this value being set.
