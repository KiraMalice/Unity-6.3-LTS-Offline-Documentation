---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Application-streamedBytes.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Application-streamedBytes.html"
source_sha256: bb5df92974c1744f92e32db2fa4ddb36b4c10f6d3442a55dade746a4943c6144
---

**Method group is Obsolete**

# [Application](Application.md).streamedBytes

## Declaration

```csharp
Obsolete 

public static int streamedBytes;
```

### Description

How many bytes have we downloaded from the main unity web stream (Read Only).

In the Web Player (obsolete now), this property returns the number of compressed bytes downloaded so far. It always returns zero.  
  
Additional resources: [GetStreamProgressForLevel](Application.GetStreamProgressForLevel.md) function.

```csharp
using UnityEngine;
using UnityEngine.UI;

class Example : MonoBehaviour
{
    Text byteDisplay;
    void Start()
    {
        byteDisplay = GetComponent<Text>();
    }

    // Prints to a Text UI how many bytes we have streamed.
    void Update()
    {
        byteDisplay.text = "Streamed Bytes: " + Application.streamedBytes.ToString();
    }
}
```

From Unity version 5.4.0 onwards, webplayer support was discontinued.
