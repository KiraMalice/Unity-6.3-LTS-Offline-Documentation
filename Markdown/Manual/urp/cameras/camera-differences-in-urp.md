---
unity_version: "6000.3"
documentation_set: "Manual"
source_html: "Manual/urp/cameras/camera-differences-in-urp.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/Manual/urp/cameras/camera-differences-in-urp.html"
source_sha256: cd6f5185883bc709ee4d93389490146eee4bd236f76c777ebeeeddf0eff8277f
---

# Introduction to cameras in URP

URP cameras use the following:

- The [Universal Additional Camera Data](../universal-additional-camera-data.md) component, which extends the Camera component’s functionality and allows URP to store additional camera-related data.
- The [Render Type](../camera-types-and-render-type.md) setting, which defines the two types of camera in URP: Base and Overlay.
- The [Camera Stacking](../camera-stacking.md) system, which allows you to layer the output of multiple Cameras into a single combined output.
- The [Volume](../Volumes.md) system, which allows you to apply [post-processing effects](../integration-with-post-processing.md) to a camera based on the position of a Transform in your scene.
- The [Camera component](../camera-component-reference.md), which exposes URP-specific properties in the Inspector.

For a general introduction to how cameras work in Unity, and examples of common Camera workflows, refer to [Cameras](https://docs.unity3d.com/Manual/CamerasOverview.html).

## Additional resources

- [Cameras in the Built-In Render Pipeline](../../cameras-birp.md)
