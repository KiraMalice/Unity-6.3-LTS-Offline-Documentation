---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ArticulationReducedSpace-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ArticulationReducedSpace-ctor.html"
source_sha256: 09ab540b1a888ef7c02f62737e1ff5a54c78f9d114e02ba3c293cd524946dd0a
---

# ArticulationReducedSpace Constructor

## Declaration

```csharp
public ArticulationReducedSpace(float a);
```

## Declaration

```csharp
public ArticulationReducedSpace(float a,
float b);
```

## Declaration

```csharp
public ArticulationReducedSpace(float a,
float b,
float c);
```

### Parameters

| Parameter | Description |
| --- | --- |
| a | Coordinate of the first degree of freedom. |
| b | Coordinate of the second degree of freedom. |
| c | Coordinate of the third degree of freedom. |

### Description

Stores coordinates in reduced space.

Used in conjunction with joint parameter accessors in reduced coordinate space, for instance: ArticulationBody.jointPosition.  
  
Currently, an articulation body can have up to three degrees of freedom:

- a fixed joint has no degrees of freedom;
- a revolute joint has one rotational degree of freedom -- rotation around the X axis, called twist;
- a prismatic joint has one translational degree of freedom -- translation along X, Y, or Z axis;
- a spherical joint has up to three, depending on the amount of unlocked motions. Currently, if only one axis is unlocked, then the amount of degrees of freedom will be reported as 1, and 3 otherwise. The order of axes is as follows: first is twist, then the two swing values.
