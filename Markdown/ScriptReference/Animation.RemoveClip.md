---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animation.RemoveClip.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animation.RemoveClip.html"
source_sha256: 1f7d40cf16a3b651695ee692d07d2a0beb0f3d937780499b1b95fa1801916320
---

# [Animation](Animation.md).RemoveClip

[Switch to Manual](../Manual/class-Animation.md "Go to Animation Component in the Manual")

## Declaration

```csharp
public void RemoveClip(AnimationClip clip);
```

### Description

Remove clip from the animation list.

This willl remove the clip and any animation states based on it.

---

## Declaration

```csharp
public void RemoveClip(string clipName);
```

### Description

Remove clip from the animation list.

This willl remove the animation state that match the name.
