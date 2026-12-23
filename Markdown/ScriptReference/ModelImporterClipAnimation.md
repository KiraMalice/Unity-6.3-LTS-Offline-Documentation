---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ModelImporterClipAnimation.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ModelImporterClipAnimation.html"
source_sha256: 8aef6fd02022507e2c6c2c0ccd69ae953bd25607646b640ba6b15e3ef9360eb0
---

# ModelImporterClipAnimation

class in
UnityEditor

## Declaration

```csharp

```

### Description

Animation clips to split animation into.

### Properties

| Property | Description |
| --- | --- |
| [additiveReferencePoseFrame](ModelImporterClipAnimation-additiveReferencePoseFrame.md) | The additive reference pose frame. |
| [curves](ModelImporterClipAnimation-curves.md) | Additionnal curves that will be that will be added during the import process. |
| [cycleOffset](ModelImporterClipAnimation-cycleOffset.md) | Offset to the cycle of a looping animation, if a different time in it is desired to be the start. |
| [events](ModelImporterClipAnimation-events.md) | AnimationEvents that will be added during the import process. |
| [firstFrame](ModelImporterClipAnimation-firstFrame.md) | First frame of the clip. |
| [hasAdditiveReferencePose](ModelImporterClipAnimation-hasAdditiveReferencePose.md) | Enable to defines an additive reference pose. |
| [heightFromFeet](ModelImporterClipAnimation-heightFromFeet.md) | Keeps the feet aligned with the root transform position. |
| [heightOffset](ModelImporterClipAnimation-heightOffset.md) | Offset to the vertical root position. |
| [keepOriginalOrientation](ModelImporterClipAnimation-keepOriginalOrientation.md) | If true, uses the root rotation from the source animation without modification. If false, Unity derives and applies root rotation based on the clip's import settings. |
| [keepOriginalPositionXZ](ModelImporterClipAnimation-keepOriginalPositionXZ.md) | If true, uses the root horizontal position from the source animation without modification. If false, Unity derives and applies root horizontal motion based on the clip's import settings. |
| [keepOriginalPositionY](ModelImporterClipAnimation-keepOriginalPositionY.md) | If true, uses the root vertical position from the source animation without modification. If false, Unity derives and applies root vertical motion based on the clip's import settings. |
| [lastFrame](ModelImporterClipAnimation-lastFrame.md) | Last frame of the clip. |
| [lockRootHeightY](ModelImporterClipAnimation-lockRootHeightY.md) | Enable to make vertical root motion be baked into the movement of the bones. Disable to make vertical root motion be stored as root motion. |
| [lockRootPositionXZ](ModelImporterClipAnimation-lockRootPositionXZ.md) | Enable to make horizontal root motion be baked into the movement of the bones. Disable to make horizontal root motion be stored as root motion. |
| [lockRootRotation](ModelImporterClipAnimation-lockRootRotation.md) | Enable to make root rotation be baked into the movement of the bones. Disable to make root rotation be stored as root motion. |
| [loop](ModelImporterClipAnimation-loop.md) | Determines whether the animation clip should loop continuously. |
| [loopPose](ModelImporterClipAnimation-loopPose.md) | Enable to make the motion loop seamlessly. |
| [loopTime](ModelImporterClipAnimation-loopTime.md) | Controls whether Unity blends the first and last frames to create smooth time-based looping. |
| [maskNeedsUpdating](ModelImporterClipAnimation-maskNeedsUpdating.md) | Returns true when the source AvatarMask has changed. This only happens when ModelImporterClipAnimation.maskType is set to ClipAnimationMaskType.CopyFromOther To force a reload of the mask, simply set ModelImporterClipAnimation.maskSource to the desired AvatarMask. |
| [maskSource](ModelImporterClipAnimation-maskSource.md) | The AvatarMask used to mask transforms during the import process. |
| [maskType](ModelImporterClipAnimation-maskType.md) | Define mask type. |
| [mirror](ModelImporterClipAnimation-mirror.md) | Mirror left and right in this clip. |
| [name](ModelImporterClipAnimation-name.md) | Clip name. |
| [rotationOffset](ModelImporterClipAnimation-rotationOffset.md) | Offset in degrees to the root rotation. |
| [takeName](ModelImporterClipAnimation-takeName.md) | Take name. |
| [wrapMode](ModelImporterClipAnimation-wrapMode.md) | The wrap mode of the animation. |

### Public Methods

| Method | Description |
| --- | --- |
| [ConfigureClipFromMask](ModelImporterClipAnimation.ConfigureClipFromMask.md) | Copy the mask settings from an AvatarMask to the clip configuration. |
| [ConfigureMaskFromClip](ModelImporterClipAnimation.ConfigureMaskFromClip.md) | Copy the current masking settings from the clip to an AvatarMask. |
