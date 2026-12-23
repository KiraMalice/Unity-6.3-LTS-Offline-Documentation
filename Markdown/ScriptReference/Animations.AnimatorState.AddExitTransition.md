---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animations.AnimatorState.AddExitTransition.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animations.AnimatorState.AddExitTransition.html"
source_sha256: 18b793f9e21e1303a992ac2ef8bb0febfbcfedc737b4ab2a5559d9567f46f152
---

# [AnimatorState](Animations.AnimatorState.md).AddExitTransition

## Declaration

```csharp
public Animations.AnimatorStateTransition AddExitTransition();
```

## Declaration

```csharp
public Animations.AnimatorStateTransition AddExitTransition(bool defaultExitTime);
```

### Parameters

| Parameter | Description |
| --- | --- |
| defaultExitTime | If true, the exit time will be the equivalent of 0.25 second. |

### Returns

**AnimatorStateTransition**
The [AnimatorStateTransition](Animations.AnimatorStateTransition.md) that was added.

### Description

Utility function to add an outgoing transition to the exit of the state's parent state machine.

The transition asset that is created is added as a sub asset of the state.  
An example showing usage of this API can be found at the [AnimatorController](Animations.AnimatorController.md) page.
