---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animations.IAnimationWindowPreview.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animations.IAnimationWindowPreview.html"
source_sha256: 3c4ca5c054a7971c8399b906e7c9c5be44ecde25eab1167ff36fcd7cab4e585c
---

# IAnimationWindowPreview

interface in
UnityEngine.Animations

## Declaration

```csharp

```

### Description

Allows a class to modify how an [AnimationClip](AnimationClip.md) is sampled in the Animation window by providing its own [Playable](Playables.Playable.md) nodes to the Animation window [PlayableGraph](Playables.PlayableGraph.md). The class must also inherit from [MonoBehaviour](MonoBehaviour.md).

Additional resources: [AnimationScriptPlayable](Animations.AnimationScriptPlayable.md)

```csharp
using UnityEngine;
using UnityEngine.Animations;
using UnityEngine.Playables;

[RequireComponent(typeof(Animator))]
public class ExampleScript : MonoBehaviour, IAnimationWindowPreview
{
    public Vector3 offset = Vector3.zero;

    private AnimationScriptPlayable m_Playable;
    private AnimationJob m_Job;
    private Vector3 m_CurrentOffset;

    struct AnimationJob : IAnimationJob
    {
        public TransformStreamHandle transform;
        public Vector3 offset;

        public void ProcessRootMotion(AnimationStream stream)
        {
            Vector3 position = transform.GetLocalPosition(stream);
            position += offset;

            transform.SetLocalPosition(stream, position);
        }

        public void ProcessAnimation(AnimationStream stream)
        {
        }
    }

    public void StartPreview()
    {
        m_CurrentOffset = offset;
    }

    public void StopPreview()
    {
    }

    public void UpdatePreviewGraph(PlayableGraph graph)
    {
        if (m_CurrentOffset != offset)
        {
            m_Job.offset = offset;
            m_Playable.SetJobData(m_Job);

            m_CurrentOffset = offset;
        }
    }

    public Playable BuildPreviewGraph(PlayableGraph graph, Playable input)
    {
        Animator animator = GetComponent<Animator>();

        m_Job = new AnimationJob();
        m_Job.transform = animator.BindStreamTransform(transform);
        m_Job.offset = offset;

        m_Playable = AnimationScriptPlayable.Create(graph, m_Job, 1);

        graph.Connect(input, 0, m_Playable, 0);

        return m_Playable;
    }
}
```

### Public Methods

| Method | Description |
| --- | --- |
| [BuildPreviewGraph](Animations.IAnimationWindowPreview.BuildPreviewGraph.md) | Appends custom Playable nodes to the Animation window PlayableGraph. |
| [StartPreview](Animations.IAnimationWindowPreview.StartPreview.md) | Notification callback when the Animation window starts previewing an AnimationClip. |
| [StopPreview](Animations.IAnimationWindowPreview.StopPreview.md) | Notification callback when the Animation window stops previewing an AnimationClip. |
| [UpdatePreviewGraph](Animations.IAnimationWindowPreview.UpdatePreviewGraph.md) | Notification callback when the Animation Window updates its PlayableGraph before sampling an AnimationClip. |
