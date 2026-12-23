---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Plane-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Plane-ctor.html"
source_sha256: b4d04d6ef8a686a9cdc3b68c2ff011058e276128d9f55df5f2cde9858888d660
---

# Plane Constructor

## Declaration

```csharp
public Plane(Vector3 inNormal,
Vector3 inPoint);
```

### Description

Creates a plane.

Resulting plane has normal `inNormal` and goes through a point `inPoint`.  
  
`inNormal` must be a normalized vector.

---

## Declaration

```csharp
public Plane(Vector3 inNormal,
float d);
```

### Description

Creates a plane.

Resulting plane has normal `inNormal` and distance `d`.  
  
The distance is measured from the Plane to the origin, along the Plane's normal.  
  
Note, this means a positive value for distance results in the Plane facing towards the origin. A negative distance value results in the Plane facing away from the origin.  
  
`inNormal` must be a normalized vector.

---

## Declaration

```csharp
public Plane(Vector3 a,
Vector3 b,
Vector3 c);
```

### Description

Creates a plane.

The resulting plane goes through the given three points. The points go around clockwise as you look down on the top surface of the plane.
