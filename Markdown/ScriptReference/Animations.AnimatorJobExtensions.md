---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animations.AnimatorJobExtensions.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animations.AnimatorJobExtensions.html"
source_sha256: f2d6cb5643a6f17f74f9bb651f09b5d9c9aad123c78bdd5f642e0626dbc1cba5
---

# AnimatorJobExtensions

class in
UnityEngine.Animations

/

Implemented in:[UnityEngine.AnimationModule](UnityEngine.AnimationModule.md)

## Declaration

```csharp

```

### Description

Static class providing extension methods for [Animator](Animator.md) and the animation C# jobs.

The extension methods in this class can directly be used on an [Animator](Animator.md).  
  
Additional resources: [IAnimationJobPlayable](Animations.IAnimationJobPlayable.md).

### Static Methods

| Method | Description |
| --- | --- |
| [AddJobDependency](Animations.AnimatorJobExtensions.AddJobDependency.md) | Creates a dependency between animator jobs and the job represented by the supplied job handle. To add multiple job dependencies, call this method for each job that need to run before the Animator's jobs. |
| [BindCustomStreamProperty](Animations.AnimatorJobExtensions.BindCustomStreamProperty.md) | Create a custom property in the AnimationStream to pass extra data to downstream animation jobs in your graph. Custom properties created in the AnimationStream do not exist in the scene. |
| [BindSceneProperty](Animations.AnimatorJobExtensions.BindSceneProperty.md) | Create a PropertySceneHandle representing the new binding on the Component property of a Transform in the Scene. |
| [BindSceneTransform](Animations.AnimatorJobExtensions.BindSceneTransform.md) | Create a TransformSceneHandle representing the new binding between the Animator and a Transform in the Scene. |
| [BindStreamProperty](Animations.AnimatorJobExtensions.BindStreamProperty.md) | Create a PropertyStreamHandle representing the new binding on the Component property of a Transform already bound to the Animator. |
| [BindStreamTransform](Animations.AnimatorJobExtensions.BindStreamTransform.md) | Create a TransformStreamHandle representing the new binding between the Animator and a Transform already bound to the Animator. |
| [CloseAnimationStream](Animations.AnimatorJobExtensions.CloseAnimationStream.md) | Close a stream that has been opened using OpenAnimationStream. |
| [OpenAnimationStream](Animations.AnimatorJobExtensions.OpenAnimationStream.md) | Open a new stream on the Animator. |
| [ResolveAllSceneHandles](Animations.AnimatorJobExtensions.ResolveAllSceneHandles.md) | Newly created handles are always resolved lazily on the next access when the jobs are run. To avoid a cpu spike while evaluating the jobs you can manually resolve all handles from the main thread. |
| [ResolveAllStreamHandles](Animations.AnimatorJobExtensions.ResolveAllStreamHandles.md) | Newly created handles are always resolved lazily on the next access when the jobs are run. To avoid a cpu spike while evaluating the jobs you can manually resolve all handles from the main thread. |
| [UnbindAllSceneHandles](Animations.AnimatorJobExtensions.UnbindAllSceneHandles.md) | Removes all PropertySceneHandles and TransformSceneHandles associated with the Animator instance. Use this method to manage the lifecycle of scene handles when the animated hierarchy changes. |
| [UnbindAllStreamHandles](Animations.AnimatorJobExtensions.UnbindAllStreamHandles.md) | Removes all PropertyStreamHandles and TransformStreamHandles associated with the Animator instance. Use this method to manage the lifecycle of stream handles when the animated hierarchy changes. |
