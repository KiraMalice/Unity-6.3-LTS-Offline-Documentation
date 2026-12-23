---
unity_version: "6000.3"
documentation_set: "Manual"
source_html: "Manual/shadow-cascades-performance.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/Manual/shadow-cascades-performance.html"
source_sha256: 90b531434b37ed63cacb600e0a20e9d50936fe03c1090846d17e4fad15df15cd
---

# Performance impact of shadow cascades

Increasing the number of shadow cascades increases the number of draw calls in the shadow rendering pass, which has a negative impact on rendering performance.

Reducing the number of shadow cascades lets you significantly reduce the number of shadow rendering draw calls.

A lower number of shadow cascades might reduce the visual quality of shadows in the scene. Choose the number of cascades based on the performance and visual quality requirements of your project on a scene-by-scene basis.

You can configure different shadow cascade settings and shadow resolution settings for different quality levels using multiple URP assets.
