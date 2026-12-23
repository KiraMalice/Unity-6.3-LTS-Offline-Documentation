---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AndroidJNI.GetDirectSByteBuffer.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AndroidJNI.GetDirectSByteBuffer.html"
source_sha256: 9bbfdb2d0eeaf71bc4bafe94427641329ba4722b5f07a467f68a4ff98d2714f9
---

# [AndroidJNI](AndroidJNI.md).GetDirectSByteBuffer

## Declaration

```csharp
public static NativeArray<sbyte> GetDirectSByteBuffer(IntPtr buffer);
```

### Description

Returns the NativeArray backed by the same memory region as the given direct java.nio.Buffer.

Additional resources: [AndroidJNI.GetDirectBufferAddress](AndroidJNI.GetDirectBufferAddress.md).
