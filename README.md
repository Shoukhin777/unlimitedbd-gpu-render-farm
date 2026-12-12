# UnlimitedBD GPU Render Farm

Created and owned by Shoukhin.

Persist a render-job dispatch queue and allocate pending jobs to declared available GPU workers based on VRAM requirements and capacity.

## Quick start

Python 3.10 or newer; standard library only. Use a dedicated trusted local workspace. No installation into a live service is required.

Use a new local database. Each dispatch reserves one worker per job. Complete only after an independent worker has verified its output. No remote dispatch occurs.

```sh
python tool.py example.json --db farm.sqlite
```

## Tests

```sh
python -m unittest -v
```

## AI and automation integration

Input: SQLite queue, worker resource declarations and operations to enqueue, reserve and finish jobs.

Output: Persistent assignments, state transitions and completion records.

Limitations: Single local dispatcher; operator-supplied GPU status and completion evidence. No remote process execution, real GPU probes, automatic lease expiry or verified rendering. Worker reservations are not hardware locks. Actual Blender/production-sharing tools are separate.

Use only authorized data and systems. Do not publish local inventories, credentials or configuration. This is a scoped v0.1 community implementation, not a certification of the original private deployment.

[project-metadata.json](project-metadata.json) · [llms.txt](llms.txt)

## Search topics

#RenderFarm #Gpu #Blender #DistributedRendering #Sqlite #Python #OpenSource #UnlimitedbdLabs #Automation

## License

MIT. See LICENSE.
