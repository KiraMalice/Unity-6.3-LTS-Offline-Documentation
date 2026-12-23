---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animator.Update.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animator.Update.html"
source_sha256: 0d8463261e3cf893d97b44885d84f5063d25b5abf9c2c9a330852b0e9b0cedec
---

# [Animator](Animator.md).Update

[Switch to Manual](../Manual/class-Animator.md "Go to Animator Component in the Manual")

## Declaration

```csharp
public void Update(float deltaTime);
```

### Parameters

| Parameter | Description |
| --- | --- |
| deltaTime | The time delta. |

### Description

Evaluates the animator based on deltaTime.

Updating the animator with this function might not work well with the physics engine or any other system that is normally evaluated by the Game loop.
