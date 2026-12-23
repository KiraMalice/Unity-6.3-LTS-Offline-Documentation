---
unity_version: "6000.3"
documentation_set: "Manual"
source_html: "Manual/CameraRays-introduction.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/Manual/CameraRays-introduction.html"
source_sha256: f622aa082ad5fed50bd0439dd42767c9329d03517bf271c030075efb5cfd530c
---

# Introduction to raycasting

In the section [Understanding the View Frustum](UnderstandingFrustum.md), it was explained that any point in the camera’s view corresponds to a line in world space. It is sometimes useful to have a mathematical representation of that line and Unity can provide this in the form of a [Ray](../ScriptReference/Ray.md) object. The Ray always corresponds to a point in the view, so the Camera class provides the [ScreenPointToRay](../ScriptReference/Camera.ScreenPointToRay.md) and [ViewportPointToRay](../ScriptReference/Camera.ViewportPointToRay.md) functions. The difference between the two is that ScreenPointToRay expects the point to be provided as a pixel coordinate, while ViewportPointToRay takes normalized coordinates in the range 0..1 (where 0 represents the bottom or left and 1 represents the top or right of the view). Each of these functions returns a Ray which consists of a point of origin and a vector which shows the direction of the line from that origin. The Ray originates from the near clipping plane rather than the Camera’s transform.position point.
