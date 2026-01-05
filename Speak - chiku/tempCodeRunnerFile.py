WaitTimeoutError:
            print("Timeout: no speech")
        except sr.UnknownValueError:
            print("Could not understand speech")
        except sr.RequestError as e:
            print(f"API Error: {e}")