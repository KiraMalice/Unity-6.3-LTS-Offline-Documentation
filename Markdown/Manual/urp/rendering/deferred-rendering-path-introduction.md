---
unity_version: "6000.3"
documentation_set: "Manual"
source_html: "Manual/urp/rendering/deferred-rendering-path-introduction.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/Manual/urp/rendering/deferred-rendering-path-introduction.html"
source_sha256: ac197128c6c97e2eeffb7a848dd2050d260d1ba5c02c062396bbb5c0eca394c5
---

# Blend terrain accurately in the Deferred and Deferred+ rendering paths in URP

When blending terrain in the Forward rendering path, Unity uses multi-pass rendering to calculate lighting for four layers at a time, and alpha-blends after each set of four layers. In the Deferred rendering paths, Unity combines terrain layers in the G-buffer pass using hardware blending, four layers at a time, then calculates lighting only once during the Deferred rendering pass. The approach in the Deferred rendering paths limits how correct the combination of property values is. For example, pixel normals cannot be accurately combined using the alpha blend equation alone, because one terrain layer might contain coarse terrain detail while another layer might contain fine detail. Averaging or summing normals results in a loss of accuracy.

![Terrain layers rendered with the Forward rendering path](../../../../uploads/urp/rendering-deferred/terrain-layers-forward.png)


Terrain layers rendered with the Forward rendering path


![Terrain layers rendered with the Deferred rendering path](../../../../uploads/urp/rendering-deferred/terrain-layers-deferred.png)


Terrain layers rendered with the Deferred rendering path

## Additional resources

- [Introduction to rendering paths in URP](../rendering-paths-introduction-urp.md)
- [Render passes in the Deferred rendering path](render-passes-deferred.md)
- [Make a shader compatible with Deferred rendering path](make-shader-compatible-with-deferred.md)
