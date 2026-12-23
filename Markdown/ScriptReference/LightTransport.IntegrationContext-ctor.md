---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LightTransport.IntegrationContext-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LightTransport.IntegrationContext-ctor.html"
source_sha256: ff0786a5ea9a6d6c7cf760d5fee69cf2c5ee64f665290ecc9145ca4a48cd52d3
---

# IntegrationContext Constructor

## Declaration

```csharp
public IntegrationContext();
```

## Declaration

```csharp
public IntegrationContext(IntPtr ptr);
```

### Description

Create a new Integration context.

Constructs a new IntegrationContext object. The parameterless constructor creates a new context with default initialization, while the IntPtr constructor is used internally by the light transport system to wrap native context objects.  
  
**Usage Notes:**

- Most user code will not need to create IntegrationContext objects directly.
- Contexts are typically managed by [IWorld](LightTransport.IWorld.md) implementations.
- Manual context creation is only needed for advanced integration scenarios.
