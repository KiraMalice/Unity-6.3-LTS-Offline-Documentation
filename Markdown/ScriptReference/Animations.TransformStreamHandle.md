---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animations.TransformStreamHandle.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animations.TransformStreamHandle.html"
source_sha256: 5c83126e728fc42ff3533c7686a13da51b0f11a054b39a4506f5a46c0ee6a4ef
---

# TransformStreamHandle

struct in
UnityEngine.Animations

/

Implemented in:[UnityEngine.AnimationModule](UnityEngine.AnimationModule.md)

## Declaration

```csharp

```

### Description

Position, rotation and scale of an object in the [AnimationStream](Animations.AnimationStream.md).

```csharp
using UnityEngine;
using UnityEngine.Playables;
using UnityEngine.Animations;

public struct TransformStreamHandleJob : IAnimationJob
{
    public TransformStreamHandle handle;
    public Vector3 position;
    public Vector3 rotation;
    public Vector3 scale;

    public void ProcessRootMotion(AnimationStream stream)
    {
        // Set the new local position.
        handle.SetLocalPosition(stream, position);

        // Set the new local rotation (converted from euler).
        handle.SetLocalRotation(stream, Quaternion.Euler(rotation));

        // Set the new local scale.
        handle.SetLocalScale(stream, scale);
    }

    public void ProcessAnimation(AnimationStream stream)
    {
    }
}

[RequireComponent(typeof(Animator))]
public class TransformStreamHandleExample : MonoBehaviour
{
    public Vector3 position;
    public Vector3 rotation;
    public Vector3 scale = Vector3.one;

    PlayableGraph m_Graph;
    AnimationScriptPlayable m_AnimationScriptPlayable;

    void Start()
    {
        var animator = GetComponent<Animator>();

        m_Graph = PlayableGraph.Create("TransformStreamHandleExample");
        var output = AnimationPlayableOutput.Create(m_Graph, "output", animator);

        var animationJob = new TransformStreamHandleJob();
        animationJob.handle = animator.BindStreamTransform(gameObject.transform);
        m_AnimationScriptPlayable = AnimationScriptPlayable.Create(m_Graph, animationJob);

        output.SetSourcePlayable(m_AnimationScriptPlayable);
        m_Graph.Play();
    }

    void Update()
    {
        var animationJob = m_AnimationScriptPlayable.GetJobData<TransformStreamHandleJob>();
        animationJob.position = position;
        animationJob.rotation = rotation;
        animationJob.scale = scale;
        m_AnimationScriptPlayable.SetJobData(animationJob);
    }

    void OnDisable()
    {
        m_Graph.Destroy();
    }
}
```

Additional resources: [AnimatorJobExtensions.BindStreamTransform](Animations.AnimatorJobExtensions.BindStreamTransform.md), [PropertyStreamHandle](Animations.PropertyStreamHandle.md), [PropertySceneHandle](Animations.PropertySceneHandle.md), and [TransformSceneHandle](Animations.TransformSceneHandle.md).

### Public Methods

| Method | Description |
| --- | --- |
| [GetGlobalTR](Animations.TransformStreamHandle.GetGlobalTR.md) | Gets the position and scaled rotation of the transform in world space. |
| [GetLocalPosition](Animations.TransformStreamHandle.GetLocalPosition.md) | Gets the position of the transform relative to the parent. |
| [GetLocalRotation](Animations.TransformStreamHandle.GetLocalRotation.md) | Gets the rotation of the transform relative to the parent. |
| [GetLocalScale](Animations.TransformStreamHandle.GetLocalScale.md) | Gets the scale of the transform relative to the parent. |
| [GetLocalToParentMatrix](Animations.TransformStreamHandle.GetLocalToParentMatrix.md) | Gets the local to parent matrix of the transform. |
| [GetLocalToWorldMatrix](Animations.TransformStreamHandle.GetLocalToWorldMatrix.md) | Gets the local to world matrix of the transform. |
| [GetLocalTRS](Animations.TransformStreamHandle.GetLocalTRS.md) | Gets the position, rotation and scale of the transform relative to the parent. |
| [GetPosition](Animations.TransformStreamHandle.GetPosition.md) | Gets the position of the transform in world space. |
| [GetPositionReadMask](Animations.TransformStreamHandle.GetPositionReadMask.md) | Gets the position read mask of the transform. |
| [GetRotation](Animations.TransformStreamHandle.GetRotation.md) | Gets the rotation of the transform in world space. |
| [GetRotationReadMask](Animations.TransformStreamHandle.GetRotationReadMask.md) | Gets the rotation read mask of the transform. |
| [GetScaleReadMask](Animations.TransformStreamHandle.GetScaleReadMask.md) | Gets the scale read mask of the transform. |
| [IsResolved](Animations.TransformStreamHandle.IsResolved.md) | Returns whether this handle is resolved. |
| [IsValid](Animations.TransformStreamHandle.IsValid.md) | Returns whether this is a valid handle. |
| [Resolve](Animations.TransformStreamHandle.Resolve.md) | Bind this handle with an animated values from the AnimationStream. |
| [SetGlobalTR](Animations.TransformStreamHandle.SetGlobalTR.md) | Sets the position and rotation of the transform in world space. |
| [SetLocalPosition](Animations.TransformStreamHandle.SetLocalPosition.md) | Sets the position of the transform relative to the parent. |
| [SetLocalRotation](Animations.TransformStreamHandle.SetLocalRotation.md) | Sets the rotation of the transform relative to the parent. |
| [SetLocalScale](Animations.TransformStreamHandle.SetLocalScale.md) | Sets the scale of the transform relative to the parent. |
| [SetLocalTRS](Animations.TransformStreamHandle.SetLocalTRS.md) | Sets the position, rotation and scale of the transform relative to the parent. |
| [SetPosition](Animations.TransformStreamHandle.SetPosition.md) | Sets the position of the transform in world space. |
| [SetRotation](Animations.TransformStreamHandle.SetRotation.md) | Sets the rotation of the transform in world space. |
