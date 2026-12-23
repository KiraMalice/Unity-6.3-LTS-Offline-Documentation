---
unity_version: "6000.3"
documentation_set: "Manual"
source_html: "Manual/AvatarCreationandSetup.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/Manual/AvatarCreationandSetup.html"
source_sha256: 613b66625f46ab323b07520870125021218f930648dcb29b20ccbd1c435781b5
---

# Humanoid Avatar

Unity’s Animation System has special features for working with humanoid characters. Because humanoid characters are so common in games, Unity provides a specialized workflow, and an extended tool set for humanoid animations.

[The Avatar system](ConfiguringtheAvatar.md) is how Unity identifies that a particular animated model is a humanoid, and which parts of the model correspond to the legs, arms, head, and body.

Because of the similarity in bone structure between different humanoid characters, it is possible to map animations from one humanoid character to another.

![Unitys Avatar structure](../../uploads/Main/AvatarIntro.jpg)


Unity’s Avatar structure

The following topics provide more details on humanoid animation and root motion:

| **Topic** | **Description** |
| --- | --- |
| **[Retarget humanoid animation](Retargeting.md)** | Reuse humanoid clips on different models after you configure each Avatar. |
| **[Inverse Kinematics](InverseKinematics.md)** | Use inverse kinematics to pose joints from a fixed point. |
| **[How Root Motion works](RootMotion.md)** | Learn how body and root transforms drive character motion from clips. |
| **[Scripting Root Motion](ScriptingRootMotion.md)** | Move characters from in-place clips using curves, controllers, and the `OnAnimatorMove` API. |
| **[Avatar Mapping tab reference](class-Avatar.md)** | Reference for mapping bones to the humanoid Avatar. |
| **[Avatar Muscle and Settings tab reference](MuscleDefinitions.md)** | Reference for muscle limits, previews, and range-of-motion settings on an Avatar. |
| **[Avatar Mask window reference](class-AvatarMask.md)** | Reference for masking humanoid body regions or transform paths in animation. |
| **[Human Template window reference](class-HumanTemplate.md)** | Reference for editing saved Human Template bone mappings. |

## Additional resources

- [Importing a model with humanoid animations](ConfiguringtheAvatar.md)
- [Use Animation curves](animeditor-AnimationCurves.md)
