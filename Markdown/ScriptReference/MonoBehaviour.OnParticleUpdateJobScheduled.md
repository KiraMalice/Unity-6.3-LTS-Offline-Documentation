---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/MonoBehaviour.OnParticleUpdateJobScheduled.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/MonoBehaviour.OnParticleUpdateJobScheduled.html"
source_sha256: 44e06dc4657bec671f2fa5258965f5f3a99d478a7d0f67690f8a138979b8e4bc
---

# [MonoBehaviour](MonoBehaviour.md).OnParticleUpdateJobScheduled()

[Switch to Manual](../Manual/class-MonoBehaviour.md "Go to MonoBehaviour Component in the Manual")

## Declaration

```csharp

```

### Description

OnParticleUpdateJobScheduled is called when a Particle System's built-in update job has been scheduled.

This can be used to attach custom managed jobs to run after the default particle update.

```csharp
using UnityEngine;
using UnityEngine.ParticleSystemJobs;

public class JobScript : MonoBehaviour
{
    void OnParticleUpdateJobScheduled()
    {
        ParticleSystem ps = GetComponent<ParticleSystem>();
        new UpdateParticlesJob { m_DeltaTime = Time.deltaTime }.Schedule(ps);
    }

    struct UpdateParticlesJob : IJobParticleSystem
    {
        public float m_DeltaTime;

        public void Execute(ParticleSystemJobData particles)
        {
            var positionsY = particles.positions.x;

            for (int i = 0; i < particles.count; i++)
            {
                positionsY[i] += 3.0f * m_DeltaTime;
            }
        }
    }
}
```

In order to retrieve detailed information about all the collisions caused by the [ParticleSystem](ParticleSystem.md), [ParticlePhysicsExtensions.GetTriggerParticles](ParticlePhysicsExtensions.GetTriggerParticles.md) must be used to retrieve the array of [Particle](ParticleSystem.Particle.md).
