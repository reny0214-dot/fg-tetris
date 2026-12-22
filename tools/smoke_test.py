"""Headless smoke test: drive the web build through menus and modes."""
import asyncio, os, sys, runpy
os.environ["SDL_VIDEODRIVER"] = "dummy"; os.environ["SDL_AUDIODRIVER"] = "dummy"
import pygame
web = sys.argv[1]; os.chdir(web); sys.path.insert(0, web)

def click(x, y):
    for t in (pygame.MOUSEMOTION, pygame.MOUSEBUTTONDOWN, pygame.MOUSEBUTTONUP):
        pygame.mouse.set_pos((x, y)) if hasattr(pygame.mouse, "set_pos") else None
        pygame.event.post(pygame.event.Event(t, pos=(x, y), button=1, rel=(0, 0), buttons=(0, 0, 0)))

def key(k):
    pygame.event.post(pygame.event.Event(pygame.KEYDOWN, key=k, mod=0, unicode="", scancode=0))
    pygame.event.post(pygame.event.Event(pygame.KEYUP, key=k, mod=0, unicode="", scancode=0))

async def driver(mode_xy):
    frames = 0
    await asyncio.sleep(0.5)
    click(160, 90); await asyncio.sleep(0.5)      # select mode
    click(*mode_xy); await asyncio.sleep(1.0)     # pick mode
    for k in [pygame.K_LEFT, pygame.K_RIGHT, pygame.K_UP, pygame.K_DOWN, pygame.K_SPACE] * 12 + [pygame.K_a, pygame.K_d, pygame.K_w, pygame.K_LSHIFT]:
        key(k); await asyncio.sleep(0.05)
    await asyncio.sleep(2)
    pygame.image.save(pygame.display.get_surface(), os.path.join(os.environ.get("SHOT_DIR", "."), "shot_%d.png" % mode_xy[0]))
    print("OK", mode_xy, flush=True); os._exit(0)

orig_run = asyncio.run
def patched(coro):
    async def both():
        asyncio.get_event_loop().create_task(driver(MODE))
        await coro
    orig_run(both())
MODE = tuple(map(int, sys.argv[2].split(",")))
asyncio.run = patched
try:
    runpy.run_path("main.py", run_name="__main__")
except SystemExit:
    pass
except Exception as e:
    import traceback; traceback.print_exc(); os._exit(1)
print("game loop ended early", flush=True); os._exit(2)
