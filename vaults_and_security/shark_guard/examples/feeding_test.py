from shark_guard import SharkGuard, StingKeyError

if __name__ == "__main__":
    shark = SharkGuard()
    prey = "Top Secret 10k Client Information"
    print(f"SURFACE DATA: {prey}")

    clamped = shark.clamp(prey)
    print(f"ENCRYPTED BLOB: {clamped.decode()[:30]}...")

    print("\n---INITIATING SOVEREIGN RESTORE---")
    
    try:
        result = shark.release(clamped)
        print(f"RESTORED NUTRIENT: {result}")

    except StingKeyError as e: 
        print(f"SYNDICATE ALERT: {e}")

    except Exception as e: 
        print(f"GENERAL SYSTEM FAILURE: {e}")