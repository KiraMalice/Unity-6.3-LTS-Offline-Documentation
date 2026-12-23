---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animations.AnimatorController.CreateAnimatorControllerAtPathWithClip.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animations.AnimatorController.CreateAnimatorControllerAtPathWithClip.html"
source_sha256: 5fbf126b652246715e485d0741737c6f03a842332251de1972e7855c9db974fc
---

# [AnimatorController](Animations.AnimatorController.md).CreateAnimatorControllerAtPathWithClip

## Declaration

```csharp
public static Animations.AnimatorController CreateAnimatorControllerAtPathWithClip(string path,
AnimationClip clip);
```

### Parameters

| Parameter | Description |
| --- | --- |
| path | The path where the AnimatorController will be created. |
| clip | The default clip that will be played by the AnimatorController. |

### Description

Creates an AnimatorController at the given path, and automatically create an AnimatorLayer with an AnimatorStateMachine that will add a State with the AnimationClip in it.

This function pushes an Undo operation.
