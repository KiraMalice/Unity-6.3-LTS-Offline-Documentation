---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/RelativeJoint2D-autoConfigureOffset.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/RelativeJoint2D-autoConfigureOffset.html"
source_sha256: d2d3a61b1a5beff318d10a8d22faef5065d59824aa624c67d4f871cead71155e
---

# [RelativeJoint2D](RelativeJoint2D.md).autoConfigureOffset

## Declaration

```csharp
public bool autoConfigureOffset;
```

### Description

Should both the `linearOffset` and `angularOffset` be calculated automatically?

When true, both the `linearOffset` and `angularOffset` properties will be calculated automatically to match the relative distance/angle between the two connected rigid-bodies. When false, the `linearOffset` and `angularOffset` properties can be configured manually.
