---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AndroidJNI.GetDirectByteBuffer.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AndroidJNI.GetDirectByteBuffer.html"
source_sha256: 3521f616b3271a81277b9218d0dc4e834ba161ce17746a709b3f5420f4d59e06
---

# [AndroidJNI](AndroidJNI.md).GetDirectByteBuffer

## Declaration

```csharp
public static NativeArray<byte> GetDirectByteBuffer(IntPtr buffer);
```

### Description

Returns the NativeArray backed by the same memory region as the given direct java.nio.Buffer.

Additional resources: [AndroidJNI.GetDirectBufferAddress](AndroidJNI.GetDirectBufferAddress.md).
