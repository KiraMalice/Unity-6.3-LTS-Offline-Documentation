---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AndroidJavaObject.GetRawObject.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AndroidJavaObject.GetRawObject.html"
source_sha256: 84cd7e90013ccffd6eba077eba3c253c1ac430f7214fc7377b3a821d118b6fca
---

# [AndroidJavaObject](AndroidJavaObject.md).GetRawObject

## Declaration

```csharp
public IntPtr GetRawObject();
```

### Description

Retrieves the raw `jobject` pointer to the Java object.  
  
**Note:** Using raw JNI functions requires advanced knowledge of the Android Java Native Interface (JNI).

Additional resources: [AndroidJavaObject.GetRawClass](AndroidJavaObject.GetRawClass.md)

```csharp
using System;
using UnityEngine;

public class AndroidJavaObjectGetRawObjectExample: MonoBehaviour
{
    void Start()
    {
        using (AndroidJavaObject javaObject = new AndroidJavaObject("com.example.exampleunityplugin.ExampleJavaClass"))
        {
            IntPtr rawObject = javaObject.GetRawObject();
            string message = javaObject.Call<string>("getMessage");

            Debug.Log("Message: " + message + " Pointer: "+ rawObject);
        }
    }
}
```
