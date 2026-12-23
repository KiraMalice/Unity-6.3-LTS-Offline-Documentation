---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.StyleRotate-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.StyleRotate-ctor.html"
source_sha256: bc93542a5caba519c37c5fa5d2d2c6e90089b80ad5df4d139b60c79279dbef4d
---

# StyleRotate Constructor

## Declaration

```csharp
public StyleRotate(UIElements.Rotate v);
```

### Description

Creates a StyleRotate from a [Rotate](UIElements.Rotate.md).

---

## Declaration

```csharp
public StyleRotate(UIElements.StyleKeyword keyword);
```

### Description

Creates a StyleRotate from a [StyleKeyword](UIElements.StyleKeyword.md).

---

## Declaration

```csharp
public StyleRotate(Quaternion quaternion);
```

### Description

Creates a StyleRotate from a [Quaternion](Quaternion.md).

3D rotations are only expected to work on world space panels and will cause masking issues on overlay panels.
