---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animator-writeDefaultValuesOnDisable.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animator-writeDefaultValuesOnDisable.html"
source_sha256: 1f991bf4905c422e22f4bffa30d9cbfbdcaae9e59a5e67ef3149b0c8e76ed7b7
---

# [Animator](Animator.md).writeDefaultValuesOnDisable

[Switch to Manual](../Manual/class-Animator.md "Go to Animator Component in the Manual")

## Declaration

```csharp
public bool writeDefaultValuesOnDisable;
```

### Description

Specifies whether playable graph values are reset or preserved when the [Animator](Animator.md) is disabled.

Set this property to true to reset the playable graph to its default values when the [Animator](Animator.md) is disabled.  
Set to this property to false (default value) to preserve the current state and values of the playable graph, and to call the [Animator.WriteDefaultValues](Animator.WriteDefaultValues.md) method when the [Animator](Animator.md) is disabled.  
  
  
Setting this property to false also preserves animated values when a GameObject is disabled. For example, if a GameObject has animated values from x=0 to x=3, when the GameObject is disabled, it preserves the animated value x=3.  
  
  
This property is serializable. You can save it in a Prefab.
