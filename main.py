import physics
import parameters
import cooling_model

luminosity = 1.0e36

ratio = physics.calculate_eddingtion_ratio(luminosity, parameters.SAGITTARIUS_A_MASS)

print("Eddington ratio;", ratio)

cooling_model.debug_cooling_calculation(3)