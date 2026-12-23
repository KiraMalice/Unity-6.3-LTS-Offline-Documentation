---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.Rotate-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.Rotate-ctor.html"
source_sha256: 4d2a04c33a682ca3d279cd95e9577f690e84a582c104806e5e3d3f81f23171b0
---

# Rotate Constructor

## Declaration

```csharp
public Rotate(UIElements.Angle angle,
Vector3 axis);
```

### Description

Create a Rotate struct that corresponds to a rotation around the specified axis by the provided [Angle](UIElements.Angle.md).

3D rotations are only expected to work on world space panels and will cause masking issues on overlay panels.

---

## Declaration

```csharp
public Rotate(UIElements.Angle angle);
```

### Description

Create a Rotate struct that correspond to a rotation around the z axis by the provided [Angle](UIElements.Angle.md).

---

## Declaration

```csharp
public Rotate(Quaternion quaternion);
```

### Description

Create a Rotate struct that corresponds to a rotation specified by the provided [Quaternion](Quaternion.md).

3D rotations are only expected to work on world space panels and will cause masking issues on overlay panels.
