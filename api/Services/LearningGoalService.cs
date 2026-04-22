using LearningGoalsApi.Models;
using System.Collections.Concurrent;

namespace LearningGoalsApi.Services;

public class LearningGoalService
{
    private readonly ConcurrentDictionary<Guid, LearningGoal> _store = new();
    private readonly object _lock = new();

    public IEnumerable<LearningGoal> GetAll() =>
        _store.Values.OrderBy(g => g.Priority);

    public LearningGoal? GetById(Guid id) =>
        _store.TryGetValue(id, out var goal) ? goal : null;

    public LearningGoal Create(CreateGoalRequest req)
    {
        var goal = new LearningGoal
        {
            Title = req.Title.Trim(),
            Description = req.Description?.Trim() ?? string.Empty,
            Status = req.Status,
            Priority = req.Priority,
        };
        _store[goal.Id] = goal;
        return goal;
    }

    public LearningGoal? Update(Guid id, UpdateGoalRequest req)
    {
        lock (_lock)
        {
            if (!_store.TryGetValue(id, out var existing)) return null;
            var updated = existing with
            {
                Title = req.Title?.Trim() ?? existing.Title,
                Description = req.Description?.Trim() ?? existing.Description,
                Status = req.Status ?? existing.Status,
                Priority = req.Priority ?? existing.Priority,
                UpdatedAt = DateTime.UtcNow,
            };
            _store[id] = updated;
            return updated;
        }
    }

    public bool Delete(Guid id) => _store.TryRemove(id, out _);
}
