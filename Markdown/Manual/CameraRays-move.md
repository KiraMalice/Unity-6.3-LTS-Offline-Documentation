---
unity_version: "6000.3"
documentation_set: "Manual"
source_html: "Manual/CameraRays-move.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/Manual/CameraRays-move.html"
source_sha256: 49f4c625937f0c1e7032b2d18e71f75a8dcadd77e4a27505280171e967207982
---

# Move a camera along a ray

It is sometimes useful to get a ray corresponding to a screen position and then move the camera along that ray. For example, you may want to allow the user to select an object with the mouse and then zoom in on it while keeping it “pinned” to the same screen position under the mouse (this might be useful when the camera is looking at a tactical map, for example). The code to do this is fairly straightforward:

```
using UnityEngine;
using System.Collections;

public class ExampleScript : MonoBehaviour {
    public bool zooming;
    public float zoomSpeed;
    public Camera camera;

    void Update() {
        if (zooming) {
            Ray ray = camera.ScreenPointToRay(Input.mousePosition);
            float zoomDistance = zoomSpeed * Input.GetAxis("Vertical") * Time.deltaTime;
            camera.transform.Translate(ray.direction * zoomDistance, Space.World);
        }
    }
}
```
