---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GeometryUtility.TestPlanesAABB.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GeometryUtility.TestPlanesAABB.html"
source_sha256: f907e9bf8519c3e3eb61e091e04a33ee255ad0e00f701e2e717f8b8f303c3930
---

# [GeometryUtility](GeometryUtility.md).TestPlanesAABB

## Declaration

```csharp
public static bool TestPlanesAABB(Plane[] planes,
Bounds bounds);
```

### Description

Returns true if bounds are inside the plane array.

Will return true if the bounding box is inside the planes or intersects any of the planes.  
  
The TestPlanesAABB function uses the Plane array to test whether a bounding box is in the frustum or not.  
You can use this function with CalculateFrustrumPlanes to test whether a camera's view contains an object
regardless of whether it is rendered or not.  
The test is conservative and can give false positive results. A bounding box can intersect the planes outside of the frustum because the planes are infinite and extend beyond the frustum volume. A typical false positive result is produced by a big bounding box near the frustum edge or corner.  
  
Additional resources: [GeometryUtility.CalculateFrustumPlanes](GeometryUtility.CalculateFrustumPlanes.md).

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    // Detects manually if obj is being seen by the main camera

    GameObject obj;
    Collider objCollider;

    Camera cam;
    Plane[] planes;

    void Start()
    {
        cam = Camera.main;
        planes = GeometryUtility.CalculateFrustumPlanes(cam);
        objCollider =  GetComponent<Collider>();
    }

    void Update()
    {
        if (GeometryUtility.TestPlanesAABB(planes, objCollider.bounds))
        {
            Debug.Log(obj.name + " has been detected!");
        }
        else
        {
            Debug.Log("Nothing has been detected");
        }
    }
}
```
