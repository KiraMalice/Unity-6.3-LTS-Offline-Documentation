---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/HandleUtility-placeObjectCustomPasses.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/HandleUtility-placeObjectCustomPasses.html"
source_sha256: 58b4e9f37358981243c8610e3ef57f8a55fd636bc908c112c0d7215114bd435b
---

# [HandleUtility](HandleUtility.md).placeObjectCustomPasses

## Declaration

```csharp

```

### Description

Subscribe to this event to handle object placement in the [SceneView](SceneView.md).

This delegate is invoked by [PlaceObject](HandleUtility.PlaceObject.md) when drag and dropping objects from the Hierarchy and Project views.

```csharp
using UnityEditor;
using UnityEngine;

static class PlaceObjectExample
{
    static readonly Plane s_GroundPlane = new Plane(Vector3.up, Vector3.zero);

    [InitializeOnLoadMethod]
    static void InitPlaceObjectHandler()
    {
        HandleUtility.placeObjectCustomPasses += PlaneRaycast;
    }

    // In this example, we register a plane at the scene origin to test for object placement.
    static bool PlaneRaycast(Vector2 mousePosition, out Vector3 position, out Vector3 normal)
    {
        Ray worldRay = HandleUtility.GUIPointToWorldRay(mousePosition);
        float distance;

        if (s_GroundPlane.Raycast(worldRay, out distance))
        {
            position = worldRay.GetPoint(distance);
            normal = s_GroundPlane.normal;
            return true;
        }

        position = Vector3.zero;
        normal = Vector3.up;
        return false;
    }
}
```
