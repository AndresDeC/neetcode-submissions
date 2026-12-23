class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        indices = {}

        # Guardamos cada número con su posición: {valor: índice}
        for i, n in enumerate(nums):
            indices[n] = i
        
        # Para cada número buscamos su complemento (target - n);
        # si existe en otra posición, regresamos ambos índices
        for i, n in enumerate(nums):
            diff = target - n
            if diff in indices and indices[diff] != i:
                return [i, indices[diff]]
        return []