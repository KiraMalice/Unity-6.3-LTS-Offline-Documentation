---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animations.TransformSceneHandle.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animations.TransformSceneHandle.html"
source_sha256: 94f0ba7419c6daf1189091bf29c858e12926bab02d7073f5c6ed443b61b008db
---

# TransformSceneHandle

struct in
UnityEngine.Animations

/

Implemented in:[UnityEngine.AnimationModule](UnityEngine.AnimationModule.md)

## Declaration

```csharp

```

### Description

Handle to read position, rotation and scale of an object in the Scene.

TransformSceneHandle are read-only.  
  
A TransformSceneHandle is a safe handle on a [TransformAccess](Jobs.TransformAccess.md). The [Animator](Animator.md) used to create this handle manages the validity of this handle.

```csharp
using UnityEngine;
using UnityEngine.Playables;
using UnityEngine.Animations;

public struct TransformSceneHandleJob : IAnimationJob
{
    public TransformSceneHandle handle;

    public void ProcessRootMotion(AnimationStream stream)
    {
        // Log the local position.
        var position = handle.GetLocalPosition(stream);
        Debug.LogFormat("Position: {0}", position);

        // Log the local rotation (converted from euler).
        var rotation = handle.GetLocalRotation(stream);
        Debug.LogFormat("Rotation: {0}", rotation.eulerAngles);

        // Log the local scale.
        var scale = handle.GetLocalScale(stream);
        Debug.LogFormat("Scale: {0}", scale);
    }

    public void ProcessAnimation(AnimationStream stream)
    {
    }
}

[RequireComponent(typeof(Animator))]
public class TransformSceneHandleExample : MonoBehaviour
{
    public Transform sceneTransform;

    PlayableGraph m_Graph;
    AnimationScriptPlayable m_AnimationScriptPlayable;

    void Start()
    {
        if (sceneTransform == null)
            return;

        var animator = GetComponent<Animator>();

        m_Graph = PlayableGraph.Create("TransformSceneHandleExample");
        var output = AnimationPlayableOutput.Create(m_Graph, "output", animator);

        var animationJob = new TransformSceneHandleJob();
        animationJob.handle = animator.BindSceneTransform(sceneTransform);
        m_AnimationScriptPlayable = AnimationScriptPlayable.Create(m_Graph, animationJob);

        output.SetSourcePlayable(m_AnimationScriptPlayable);
        m_Graph.Play();
    }

    void OnDisable()
    {
        if (sceneTransform == null)
            return;

        m_Graph.Destroy();
    }
}
```

Additional resources: [AnimatorJobExtensions.BindSceneTransform](Animations.AnimatorJobExtensions.BindSceneTransform.md), [PropertySceneHandle](Animations.PropertySceneHandle.md), [PropertyStreamHandle](Animations.PropertyStreamHandle.md), and [TransformStreamHandle](Animations.TransformStreamHandle.md).

### Public Methods

| Method | Description |
| --- | --- |
| [GetGlobalTR](Animations.TransformSceneHandle.GetGlobalTR.md) | Gets the position and scaled rotation of the transform in world space. |
| [GetLocalPosition](Animations.TransformSceneHandle.GetLocalPosition.md) | Gets the position of the transform relative to the parent. |
| [GetLocalRotation](Animations.TransformSceneHandle.GetLocalRotation.md) | Gets the rotation of the transform relative to the parent. |
| [GetLocalScale](Animations.TransformSceneHandle.GetLocalScale.md) | Gets the scale of the transform relative to the parent. |
| [GetLocalToParentMatrix](Animations.TransformSceneHandle.GetLocalToParentMatrix.md) | Gets the local to parent matrix of the transform. |
| [GetLocalToWorldMatrix](Animations.TransformSceneHandle.GetLocalToWorldMatrix.md) | Gets the local to world matrix of the transform. |
| [GetLocalTRS](Animations.TransformSceneHandle.GetLocalTRS.md) | Gets the position, rotation and scale of the transform relative to the parent. |
| [GetPosition](Animations.TransformSceneHandle.GetPosition.md) | Gets the position of the transform in world space. |
| [GetRotation](Animations.TransformSceneHandle.GetRotation.md) | Gets the rotation of the transform in world space. |
| [IsValid](Animations.TransformSceneHandle.IsValid.md) | Returns whether this is a valid handle. |
